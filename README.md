# Campaign Brain

**An autonomous agent that holds its entire operating history in one
SubQ Savant context window — and reasons over all of it at once.**

Most agents remember by retrieval: chunk the history, embed it, fetch
fragments when a question arrives. That works for lookup. It fails for
the questions that actually matter to a long-running agent, because their
answers are spread across the *whole* history:

- *What actually distinguishes our wins from our hundreds of losses?*
- *Which of my operating rules contradict each other — and which ones
  have I been violating in practice?*
- *Given every deadline, quota and lock state in memory, what should I
  do in the next 24 hours?*

No top-k retrieval can answer those. The evidence is everywhere at once,
and the base rates only exist in aggregate. Campaign Brain takes the
other path: assemble the agent's **complete memory** — rules, lessons
learned, every per-task status file, candidate snapshots, daily
journals, run logs — scrub the secrets out of it, and load **all of it
into a single Savant request**. The model then audits the whole campaign
in one pass, the way a human operator who had read every file would.

## The real system behind the demo

This is not a synthetic dataset. The demo corpus is the live memory of
an autonomous agent that has been hunting paid ranks in make.fun
bounties around the clock for three weeks: a 5-minute watch loop,
multi-model candidate generation, paid-zone locks, quota management,
hundreds of submissions, and a ruleset that evolved through dozens of
operator corrections. Its memory is 1,282 files; the demo loaded 353 of them (8.0M chars) under a size cap. Two entries reached paid
places; hundreds did not. The agent's own lessons file is full of
beliefs about why — some of them superstition.

Campaign Brain loads that entire history into Savant and asks it to
separate signal from superstition, audit the rulebook against actual
behavior, and write the next-24-hours brief. One request. No retrieval.

## How it uses Savant

- **One request, whole memory.** `campaign_brain.py` concatenates the
  memory files (with per-file headers), redacts secrets, and sends the
  corpus plus a structured task to `subq-savant-latest` through the
  SubQ API (`https://api.subq.ai/v1`, OpenAI-compatible).
- **Why it needs 4M context.** The demo corpus was 8.0M chars —
  2,759,029 prompt tokens in one request. A 200K or even 1M window forces retrieval, and
  retrieval destroys exactly what these questions need: aggregate base
  rates, cross-file contradictions, and evidence chains that span weeks.
  Savant's 4M-token window is what makes "read everything, then judge"
  possible at all.
- **Reasoning budget.** Savant reasons before answering, so the tool
  requests a generous `max_tokens` (64K) and reports real usage
  (`prompt_tokens`, `completion_tokens`, elapsed time) after every run.

## Demo run

12 Dec 2026, one request to `subq-savant-latest`:

```
[corpus] 353 files, 7,999,703 chars, 2,712 secrets redacted
[scrub] verified: zero claim-code shapes in corpus
[savant] one request, 8,000,844 chars
[usage] prompt=2,759,029 output=34,010 total=2,793,039 in 730.3s
        (reasoning_tokens=29,318, first answer token at 641.3s)
```

**2.76M prompt tokens in a single request.** Savant reasoned for
10.7 minutes over the whole memory, then produced a three-section
audit. Highlights, verbatim:

- *"across ~200 submissions (20 Nov–12 Dec), exactly **two** reached
  paid places… Zero paid from #1-only bounties, zero paid from the
  dozens of finals after 27 Nov, and zero paid from anything that was
  merely 'placed'."*
- *"no blind judge beat a coin flip. Yet z ≥ 1.5 + H2H ≥ 4/5 stayed a
  gate for weeks and drove GO/NO-GO decisions."* — the agent's own
  selection gate, falsified by its own benchmark, still in force.
- Rule audit with receipts: *"4 submits in 95 seconds (30 Nov);
  3 submits in 23 seconds"* against a 15-minute cooldown rule;
  double-dispatched finishers; superseded rules still cited as active
  weeks after removal.
- A deadline-ordered next-24h brief that even flags this competition
  entry itself as a pending item.

Two honest failures on the way, both now handled in the tool: a
non-streaming 12MB request was dropped by the gateway after ~4.5
silent minutes (hence streaming), and a 16K `max_tokens` budget was
spent entirely on reasoning, returning empty content (hence the
generous 64K default).

Full report: [`demo_output.md`](demo_output.md)

## Run it yourself

```bash
export SUBQ_API_KEY=...        # from console.subq.ai
python3 campaign_brain.py --memory-dir ~/your-agent-memory --question all
```

Presets: `patterns` (what distinguishes wins from losses), `audit`
(rule contradictions + violations), `brief` (next-24h priorities),
`all` (one report, three sections). Or `--ask "your own question"`.
Point `--memory-dir` at any folder of `.md`/`.txt`/`.log` memory files;
repeat the flag to layer sources in priority order. Stdlib only.

## Safety

Agent memory accumulates secrets. Before anything is sent, the tool
redacts prize claim codes, wallet addresses, API keys, passwords,
emails and account UUIDs, and reports how many redactions it made.
The demo runner additionally asserts that zero claim-code shapes
survive scrubbing before the request is made.

## License

MIT
