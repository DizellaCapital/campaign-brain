#!/usr/bin/env python3
"""Campaign Brain — an autonomous agent that holds its entire operating
history in a single SubQ Savant context window.

Most agents remember by retrieval: they chunk their history, embed it, and
fetch fragments when a question comes up. That works for lookup. It fails
for questions whose answer is spread across the whole history at once —
"what actually distinguishes our wins from our hundreds of losses?",
"which of my rules contradict each other?", "given every deadline and
quota in memory, what should I do in the next 24 hours?"

Campaign Brain takes the other path. It assembles the agent's complete
memory — operating rules, lessons learned, every per-task status file,
every candidate snapshot, daily journals, run logs — scrubs secrets out
of it, and loads ALL of it into one Savant request (4M-token context).
The model then reasons over the full history in a single pass, the way a
human operator who had read every file would.

Usage:
  export SUBQ_API_KEY=...            # from console.subq.ai
  python3 campaign_brain.py --memory-dir ~/agent-memory --question all
  python3 campaign_brain.py --memory-dir ~/agent-memory --question patterns
  python3 campaign_brain.py --memory-dir ~/agent-memory --ask "your question"

The memory dir is walked recursively; .md/.txt/.log files are included.
Secrets (claim codes, wallet addresses, API keys, emails, UUIDs) are
redacted before anything is sent.

Stdlib only. Model: subq-savant-latest (SubQ API, OpenAI-compatible).
"""

import argparse
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

BASE = "https://api.subq.ai/v1"
DEFAULT_MODEL = "subq-savant-latest"
INCLUDE_SUFFIXES = {".md", ".txt", ".log"}
# Keep the assembled corpus safely inside Savant's 4M-token window.
# ~11MB of text is roughly 2.7-3.1M tokens depending on content density.
MAX_CORPUS_CHARS = 11_000_000

# --------------------------------------------------------------------------
# Secret scrubbing — memory files accumulate credentials over time. Nothing
# leaves the machine until these patterns are redacted.
# --------------------------------------------------------------------------
SCRUB_RULES = [
    # Prize claim codes, e.g. AF-B7J2P-XXXXX-XXXXX-XXXXX (any 2-letter prefix)
    (re.compile(r"\b[A-Z]{2}-[A-Z0-9]{5}(?:-[A-Z0-9]{5}){3}\b"), "[CLAIM-CODE-REDACTED]"),
    (re.compile(r"\bAF-[A-Z0-9]{4,}(?:-[A-Z0-9]{4,}){2,}\b"), "[CLAIM-CODE-REDACTED]"),
    # "claim code: <token>" / "kode klaim <token>" in any phrasing
    (re.compile(r"(?i)(claim[_ ]?code|kode klaim)(\s*[:=]?\s*)[`'\"]?[A-Za-z0-9][A-Za-z0-9\-]{3,}"),
     r"\1\2[REDACTED]"),
    # Solana-style base58 wallet addresses (32-44 chars, no 0/O/I/l)
    (re.compile(r"\b[1-9A-HJ-NP-Za-km-z]{32,44}\b"), "[WALLET-REDACTED]"),
    # UUIDs (account / user identifiers)
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I),
     "[UUID-REDACTED]"),
    # API keys
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}\b"), "[API-KEY-REDACTED]"),
    (re.compile(r"(?i)(api[_ ]?key|secret|password|private[_ ]?key)(\s*[:=]\s*)[`'\"]?\S+"),
     r"\1\2[REDACTED]"),
    # Email addresses
    (re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b"), "[EMAIL-REDACTED]"),
]


def scrub(text: str) -> tuple[str, int]:
    """Redact secrets. Returns (clean_text, redaction_count)."""
    total = 0
    for pattern, replacement in SCRUB_RULES:
        text, n = pattern.subn(replacement, text)
        total += n
    return text, total


# --------------------------------------------------------------------------
# Corpus assembly
# --------------------------------------------------------------------------
def collect_files(roots: list[Path]) -> list[Path]:
    files: list[Path] = []
    for root in roots:
        if root.is_file():
            files.append(root)
        elif root.is_dir():
            for path in sorted(root.rglob("*")):
                if path.is_file() and path.suffix.lower() in INCLUDE_SUFFIXES:
                    files.append(path)
    return files


def assemble(roots: list[Path], max_chars: int = MAX_CORPUS_CHARS) -> tuple[str, dict]:
    """Read, scrub, and concatenate memory files into one corpus string.

    Files are added in the order given (put rules/lessons first, bulk
    history after). Assembly stops before exceeding max_chars so the
    request always fits the context window; skipped files are reported.
    """
    parts: list[str] = []
    stats = {"files_included": 0, "files_skipped": 0, "chars": 0, "redactions": 0}
    for path in collect_files(roots):
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            stats["files_skipped"] += 1
            continue
        clean, redactions = scrub(raw)
        block = f"\n\n===== FILE: {path.name} ({len(clean)} chars) =====\n{clean}"
        if stats["chars"] + len(block) > max_chars:
            stats["files_skipped"] += 1
            continue
        parts.append(block)
        stats["chars"] += len(block)
        stats["files_included"] += 1
        stats["redactions"] += redactions
    return "".join(parts), stats


# --------------------------------------------------------------------------
# Questions that only make sense with the whole history in view
# --------------------------------------------------------------------------
SYSTEM_PROMPT = (
    "You are the analytical core of an autonomous agent. The user message "
    "contains your ENTIRE operating memory: your rules, lessons, every "
    "task status file, candidate snapshots, journals and run logs. "
    "Answer from the memory as a whole, citing specific files, entries "
    "and numbers. Be brutally honest about base rates and failures. "
    "Flag anything the memory cannot determine instead of guessing."
)

QUESTIONS = {
    "patterns": (
        "PAID PATTERNS: Across every final result recorded in memory, what "
        "actually distinguishes the entries that reached paid places from "
        "the hundreds that did not? Cite specific bounties, entries, ranks "
        "and scores. Separate real signal from superstition the agent may "
        "have written into its own rules."
    ),
    "audit": (
        "RULE AUDIT: Find contradictions between rules in memory, rules "
        "that were superseded but never removed, and rules the agent "
        "violated in practice. Cite the conflicting passages and the "
        "evidence of each violation. Rank findings by operational risk."
    ),
    "brief": (
        "NEXT-24H BRIEF: Given every deadline, quota state, lock state and "
        "open thread in memory, what should the agent prioritize in the "
        "next 24 hours, in what order, and what should it explicitly stop "
        "doing? Ground every recommendation in a specific memory record."
    ),
}


def build_prompt(corpus: str, question_key: str, custom: str | None) -> str:
    if custom:
        task = custom
    elif question_key == "all":
        task = "\n\n".join(
            f"{i}. {QUESTIONS[key]}" for i, key in enumerate(QUESTIONS, 1)
        )
        task = (
            "Produce a single report with these three sections, in order. "
            "Each section must use evidence from across the whole memory, "
            "not just recent files.\n\n" + task
        )
    else:
        task = QUESTIONS[question_key]
    return (
        "===== BEGIN ENTIRE AGENT MEMORY =====\n"
        f"{corpus}\n"
        "===== END ENTIRE AGENT MEMORY =====\n\n"
        f"{task}"
    )


# --------------------------------------------------------------------------
# Savant call (OpenAI-compatible chat completions)
# --------------------------------------------------------------------------
def ask_savant(prompt: str, model: str, api_key: str,
               max_tokens: int = 64000, timeout: int = 1800) -> tuple[str, dict]:
    """One streaming request. Streaming matters at this scale: prefill +
    reasoning over millions of tokens takes minutes, and a non-streaming
    request sits silent until the gateway gives up on it. The token
    budget must cover reasoning AND the answer — at 2.76M prompt tokens
    we watched Savant spend a full 16K budget reasoning and return
    empty content. Output tokens are free, so budget generously."""
    body = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    request = urllib.request.Request(
        BASE + "/chat/completions",
        data=json.dumps(body).encode(),
        method="POST",
    )
    request.add_header("Content-Type", "application/json")
    request.add_header("Authorization", f"Bearer {api_key}")
    started = time.time()
    chunks: list[str] = []
    usage: dict = {}
    with urllib.request.urlopen(request, timeout=timeout) as response:
        for raw_line in response:
            line = raw_line.decode("utf-8", errors="replace").strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if payload == "[DONE]":
                break
            event = json.loads(payload)
            if event.get("usage"):
                usage = event["usage"]
            for choice in event.get("choices", []):
                delta = choice.get("delta", {}).get("content")
                if delta:
                    chunks.append(delta)
    usage["elapsed_seconds"] = round(time.time() - started, 1)
    return "".join(chunks), usage


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--memory-dir", action="append", required=True,
                        help="memory file or directory (repeatable, order matters)")
    parser.add_argument("--question", choices=[*QUESTIONS, "all"], default="all")
    parser.add_argument("--ask", default=None, help="custom question instead of a preset")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--max-tokens", type=int, default=64000)
    parser.add_argument("--out", default=None, help="also write the report to this file")
    args = parser.parse_args()

    api_key = os.environ.get("SUBQ_API_KEY", "")
    if not api_key:
        print("Set SUBQ_API_KEY (get one at console.subq.ai)", file=sys.stderr)
        return 2

    roots = [Path(p).expanduser() for p in args.memory_dir]
    corpus, stats = assemble(roots)
    print(f"[corpus] {stats['files_included']} files, {stats['chars']:,} chars, "
          f"{stats['redactions']} secrets redacted, "
          f"{stats['files_skipped']} files skipped (size cap)",
          file=sys.stderr)

    prompt = build_prompt(corpus, args.question, args.ask)
    print(f"[savant] one request, ~{len(prompt) // 4:,} est. prompt tokens, "
          f"model={args.model} ...", file=sys.stderr)
    text, usage = ask_savant(prompt, args.model, api_key, args.max_tokens)
    print(f"[usage] prompt={usage.get('prompt_tokens')} "
          f"output={usage.get('completion_tokens')} "
          f"total={usage.get('total_tokens')} "
          f"in {usage.get('elapsed_seconds')}s", file=sys.stderr)

    print(text)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
