# Demo run — Campaign Brain on a real agent memory

One request to `subq-savant-latest`, 12 Dec 2026. The corpus is the live
memory of an autonomous bounty-hunting agent (rules, lessons, per-bounty
status files, journals), secrets scrubbed before sending.

```
[corpus] 353 files, 7,999,703 chars, 2,712 secrets redacted
[scrub] verified: zero claim-code shapes in corpus
[savant] one request, 8,000,844 chars
[usage] prompt=2,759,029 output=34,010 total=2,793,039 in 730.3s
        (reasoning_tokens=29,318, first answer token at 641.3s)
```

Task given to Savant: (1) what distinguishes paid entries from the
hundreds that did not, (2) audit the rulebook against actual behavior,
(3) next-24-hours brief. Report below is verbatim.

---

# 1. PAID PATTERNS

**Bottom line:** across ~200 submissions (20 Nov–12 Dec), exactly **two** reached paid places: 27 Nov, total **$0.56** (claimed 28 Nov). Both came from **wide paid zones** (top 10 / top 8) in fields of ~2,000–2,700. Zero paid from #1-only bounties, zero paid from the dozens of finals after 27 Nov, and zero paid from anything that was merely "placed".

**The paid record (complete):**
- Nama band robot **#3/1.988**, judge 714.876, **$0.45** (paid top 10 = 0.50% of field).
- Alasan yang hampir berhasil **#6/2.692**, judge 726.438, **$0.11** (paid top 8 = 0.30%).
- Winning texts: 130 and 119 bytes ("The Self-Checkouts… six years. Nobody can remove it." / "…97% since midnight; Dan from IT said don't touch the router…"). The champions who beat us in those same finals: Captchas 738.053, Three Roombas 725.718, Excuse #1 814.600, #2 766.645, #3 754.923.

**Every other final was unpaid.** Closest structural misses: Solana formula R3 **#16/3.159** (696.264, top 10 paid), Pitch Jam best v3 R3 **#40/2.711** (658.190, top 10), Funniest Screenshot final **#42/643** (top 5), Agent Join **#105/2.683** (top 10), One Line 2027 **#155/2.773**, Ulasan Kucing **#176/3.480**, Out-of-Office **#221/2.472**, Pitch Jam v7 **#270/3.976**, Soccer v3 **#4.373/18.713**, Koran finals **#3.082/17.137** and **#8.275/21.294**. Doomsday v6 "placed" at **#1.169/4.261** and BTC v3 at **#346/3.110**; 1.288 and 1.324 entries were "placed" claimants, and neither paid.

**Dev-paid positions that did not convert (the strongest evidence against the old gates):**
- Horoskop "Bold Lantern" **R1 #8/2.324** (687.579, in the paid zone) → R2 #192 → final **#552/3.385** (530.040).
- Funniest Screenshot **R1 #5 → #21 → final #42**.
- BTC Race 24H v3 **#6 dev**, then v4 **#11–14 dev** → all four entries later disqualified.
- BTC Race 4H v4 **#6 paid-dev** → final **#4.703, −$10,47**.
- Stocks race v2 **dev +$95,50** → final **#5.076, −$103,00** (largest dev-vs-live swing, $198,76); BTC 24H 23 Nov dev +$27,27 → final −$31,20; 4H 29 Nov dev +$57,19 → final −$2,59.

**What actually distinguishes paid entries (real signal):**
1. **Paid width and field size.** The only wins came from bounties paying 8–10 places out of 2.0–2.7k entries. #1-only produced 0 wins in ~200 submits; the memory's own analysis records the same contrast (0.50%/0.30% vs 0.04–0.13% for later #1-only/top-3 fields).
2. **Surviving the final re-score.** The final heat re-scores from zero; dev rank is not carried. Both paid entries were in the final's paid set, not a dev board's.
3. **Screen-in.** ~64% of decided text entries were screened out (m=0); the campaign's screen-pass rate was 28.4% (97/341), with game/image ~98% screen-out. A screened entry has exactly zero chance regardless of text quality.
4. **Entry shape (necessary, not sufficient).** Both winners are short, concrete-artifact + exact-number + flat-ending lines, the same shape as the §5.17 corpus. But dozens of non-winners share that shape, so it predicts finalist-ness loosely, not payment.
5. **No churn / normal receipt.** The two wins came from bounties with ordinary submission histories; later churn produced reputation blocks (BTC 24H v5–v7 never submitted; PNG expired blocked). Force Last is one-way and burned entries.

**Superstition or falsified heuristics the rules still carry:**
- **Local z-score gate.** Calibration: Spearman **+0.19** vs real scores (n=9, not significant); blind-test means **SubQ 0.500, Gemini 0.500, ultra-550b 0.429** vs non-blind upper bound 0.722 — no blind judge beat a coin flip. Yet z ≥ 1.5 + H2H ≥ 4/5 stayed a gate for weeks and drove GO/NO-GO decisions. Concrete harm: Koran 5 v2 scored 40/40 locally, z=5.0, H2H 5/5, yet landed **#1.030**, gap 9.294 to paid; Koran 4 v3 z=2.15 → regression **#207 → #863** (−8.576 points).
- **"Dense newspaper wins."** Disproved live: v6 with 38 stories scored 970.150 vs v5 969.6; the #1 entry had 34 stories; sparse 20-story v5 (0.968341) regressed. The memory itself writes "teori densitas TERBANTAH".
- **"Practice-cache rank matters."** The Rubik/Koran practice leaders were practice replays that would score ~0 on the new final set; the actual reward was a fresh set.
- **"Rank decay = the entry got worse."** False; score freezes while the field grows, recorded at least eight times (Kalimat brutal, Turn $25, Headline, Permintaan maaf, Laptop, Bitcoin Price Call, SOL Tomorrow, Alasan "k").
- **"More versions = more chances."** 126 submits after 27 Nov produced 0 paid, and churn triggered reputation blocks.
- **"The local judge is a lever."** The benchmark says no blind judge exceeds chance; D3 Originality was even negatively correlated and was thrown out.

**Honest limit:** with n=2 paid, no statement about entry text can be statistically proven. The defensible conclusions are base-rate ones: wide paid zone, smaller field, screen-in, and a final re-score matter far more than anything the local rubric measured.

---

# 2. RULE AUDIT

Ranked by operational risk.

**1. "Never ask, execute on safety flags" vs repeated stop-and-ask (highest risk).**
Rule: mandate 18:06 WIB 29 Nov ("jangan tanya we lagi lanjut atau enggak"); EKSEKUSI LANGSUNG (8–10 Des: "JANGAN berhenti/minta konfirmasi", list explicitly *open*, exceptions only bond/on-chain/paid-resubmit/truly-no-clean-alternative). Memory shows the rule was rewritten at least six times (17:50, 17:58, 18:14, 22:24 8 Des; 10:56, 13:46, 22:49 9 Des; 23:55 10 Des).
Evidence of violation: Koran 28 builder stopped twice asking (5 Des); Vibration builders stopped 16:28 29 Nov and 08:52 1 Des; 9 Des Token Radar v9 ABORT after a security check; 10 Des Standup v1 finisher stopped under exception (4) and had to be overridden by Dizella; 12 Des finisher-1 stopped on a kit safety notice. Many STATUS lines literally say "BLOKIR … butuh go-ahead Dizella".
Risk: blocks submission every day, causes re-dispatches and lost quota.

**2. Anti-duplication / lock rule vs documented double dispatches and double submits.**
Rule: claim a lock *before* building; never run parallel jobs on the same repo.
Evidence: Tiny RLE 11 Des had **two repair finishers running at once** (af2d742a + 62143f79); Office Joke-Off 8 Des had two finishers; Koran 5 v5 had two builders on one work dir; Donut Duel had two builders; BTC Race 4H 1 Des had a **double submit** (01a2318b-2e09 superseded by 2e16, quota burned). The memory itself: "watch dan parent pernah submit entry yang sama dalam selisih menit (kuota terbakar 2x)".
Risk: burns quota and creates Force Last races.

**3. Atomic 15-minute cooldown vs recorded violations.**
Rule: 15 minutes between submits, atomically enforced by `hidden_files/submit-cooldown-gate.sh` (8 Des).
Evidence: 47 Tabs v2 landed **1m04s** after Best AI Video v3; Koran 4 v4 landed **13m08s** after v2; a **92-second** gap (Coral v2 vs Nenkmaulana98 v2); **4 submits in 95 seconds** (30 Nov); **3 submits in 23 seconds** (30 Nov). The gate script only exists because of these.
Risk: server accepted them, but reputation and fairness risk; the rule was repeatedly read stale.

**4. Race 1x vs four submissions to one BTC race.**
Rule: "Race = 1x submit saja, tanpa resubmit" (long-standing; restored 13:28 3 Des; removed 7 Des 20:23).
Evidence: BTC Race 24H had v1 01a2298d, v2 01a229d4, v3 01a229eb, v4 01a22a4f (all later disqualified); BTC Race 4H had v2–v7 across 29–30 Nov while "1x race" was quoted in the same entries.
Risk: quota waste and reputation block.

**5. Paid-zone lock ambiguity.**
Rule: "rank ≤ batas zona paid + margin aman → [LOCKED], DILARANG submit/overwrite".
Evidence: BTC 24H v3 was **#6 (paid zone on the dev board)** when v4 was submitted (#11–14); BTC 4H v3 was **#5 paid-dev** when v4 was submitted. The later rule text says "Lock HANYA dari rank leaderboard live vs paidPlaces" but never settles dev vs final. Horoskop #8 was correctly frozen, so the practice was inconsistent.
Risk: could overwrite a genuinely paid position; in these two cases it didn't convert anyway.

**6. Superseded rules still cited as active (causes wrong decisions).**
- **Cap max 3:** removed permanently 4 Des 23:48, yet 5 Des skill text says "submit cap max 2–3 per bounty (makefun-hard-rules Gate 3)", and 1 Des logs record "Koran 5 sudah 6 submit" / "Koran 6 sudah 5 submit" while the cap was nominally 3.
- **R1 top-500:** skill says "DIHAPUS PERMANEN 4 Des 2026 23:31", restored 14:17 4 Des, removed again; yet 5 Des and 9 Des entries apply "R1 > 500 = beku, jangan iterasi" as active.
- **2 regresi = STOP:** removed 6 Des 00:04; a 9 Des entry still lists it among "Yang tetap".
- **Submit tanpa lapor:** removed 8 Des 14:40; 9 Des entries still say "TIDAK dilaporkan (aturan 7 Des 18:45 WIB)".
- **Race 1x:** removed 7 Des 20:23; 8 Des entries still cite "race 1x" as a skip reason.
Risk: wrong hold/iterate decisions across many bounties.

**7. Watermark never future-dated vs repeated future-dating.**
Rule: "published_at future-scheduled TIDAK PERNAH jadi watermark" (lessons §1.10).
Evidence: advanced to 08:00Z (2 Des), 14:00Z (3 Des), 16:00Z (8 Des), 16:00Z (10 Des); each later rolled back. The lessons file itself records the same bug "kambuh berulang kali walau sudah dilarang", with sweep catches of 13, 6, 10, 3 bounties and some bounties lost entirely (kart racer missed; horror/passport games resolved before catch).
Risk: blind windows; sweep only partially compensates.

**8. Kit ban vs kit use.**
Rule: new kits banned permanently; 8 Des 22:44 approval limited to run_record fixes for **Secret Diary v4 + OLA round 4**, level 20 default elsewhere.
Evidence: kit level 166/186/189 appears across Standup Status, Solana, BTC Tomorrow, Houseplant, Excuse-81, Letter and more. Conversely, finishers aborted because "download kit baru DILARANG PERMANEN" while usable kits existed (Secret Diary v3 escalation).
Risk: both over-use (unapproved scope) and under-use (blocked fixes).

**9. Free-only vs near-paid dispatches.**
Rule: free bounties only; verify `entryFeeUsd` singular.
Evidence: "NYARIS BAYAR $1,60" — four bounties dispatched as FREE were actually $0.40; two finishers were stopped before submit. No fee is recorded as actually paid, so this is a near-miss. Also the same slug "Office Joke-Off" is recorded both as a $0.10 HARD-SKIP and as having landed entries (v1 R1 #2.112/3.071) — unresolved.
Risk: money, needs Dizella.

**10. Builder-must-not-submit vs builders submitting.**
Rule repeated everywhere: "builder TIDAK submit".
Evidence: One Word Monday was "SUBMITTED oleh builder sendiri" (2 Des); later many entries are landed by builders directly. Usually harmless without bundles, but it contradicts the hand-off model and the usage-row rationale.
Risk: medium-low, mostly bookkeeping.

**11. Reporting rules (three-way contradiction).**
LAPOR TIAP SUBMIT (8 Des 14:40) vs SUBMIT TANPA LAPOR (7 Des 18:45) vs daily-report-to-file-only. Final: per-submit reports in chat, daily report to file. Logs after each change cite the wrong one (see finding 6).
Risk: low-medium (noise, not submissions).

**12. "Never repeat the same mistake" (§5.18) vs repeated same mistakes.**
Evidence: watermark bug repeated 5+, the priority-is-not-a-ban error happened twice (game/image 8 Des, mode focus 9 Des), duplicate dispatches and cooldown misses repeated. The memory itself admits both.
Risk: meta, but it's the root of findings 2–4 and 7.

---

# 3. NEXT-24H BRIEF

**State assumption:** last verified records are ~12 Dec 17:4x WIB. Per-bounty quota resets **13 Dec 00:00Z = 07:00 WIB** (5/day standard; the exact per-bounty number must come from that bounty's quota endpoint, never from a worker's claim). Ranks below are from memory and must be re-read live first because boards are blind and move fast.

**Priority order (do first, in this order):**

1. **Baccarat v3, today at/after 19:13 WIB.** First read the live rank (around-you slice). If rank 1–3 with a safe margin → `[LOCKED]`, do NOT submit. Otherwise submit the v3 artifact through `submit-cooldown-gate.sh`; it is already SUBMIT-READY and the blind slot reopens at 19:13 WIB. Deadline 13 Des 19:10 WIB, paid top 10, quota was 4/5 on 11 Des. This is the only already-built submission with a slot today.

2. **One Line for 2027 final, today 22:45 WIB.** v4 landed 13:16 WIB; the board is blind and the quota was day-left 4/5 at 11:04 WIB. Check the live rank; only submit one more gated evolution if the A/B gate passes and rank is outside top 3. Otherwise hold. Paid top 10; it is in the focus set.

3. **At 00:00Z (07:00 WIB), the 13 Dec cluster, strictly in deadline order:** Standup 02:25 → 3-Ingredient 04:50 → Phone Dies 05:05 → It Works 05:45 → Laptop 06:25 → Restart 06:45 → Robots 06:49 → Dog Yelp 06:50 → Excuse-81 07:05 → Letter Crypto 07:15 → Excuse-90 07:30 → Donut 08:00. For each: (a) live rank first; if rank 1–3 safe, skip; (b) if open, submit only an evolution that passes the A/B gate; (c) use the fresh 5/day quota only for gate-passing entries. This is the "KEJAR BOUNTY MAU TUTUP … KEJAR TOP RANK 1-3" rule (11 Des 22:29, updated 22:40), which explicitly says deadline order is priority, not a ban on later bounties.

4. **Monitor-only, no submits:** Moon (12:45 today — verify final), BTC Ledger (entries closed 11 Des 19:00 WIB; final window 11–14 Des; never resubmit), Token Radar until 14 Des 17:00 (v6 R7; stop estimator families), Knapsack final (v5.8 unranked, 06:36 WIB 12 Des).

5. **SubQ Contextmaxxing (deadline 15 Des 23:59 PT = 16 Des 14:59 WIB).** Check demo session `proc_0dfadf883930`. If output exists: sanitize it, fill the README and X-draft placeholders, then **stop and get Dizella's approval** before making the repo public, posting on X, or submitting the form.

6. **Desk Rego poll.** Every run check `/api/desk/campaigns/spec-rego/units`; no leaf is open now (L008 was settled to v-p-vacuity in 13 seconds, L021/L022 not posted). If a leaf posts, pre-study DESIGN.md and the hook pattern before posting; speed is everything.

7. **Housekeeping.** Verify locks have owners (no stale locks), no duplicate finishers, monitor-ids complete; refresh Bar Bounty only on material changes.

**Explicitly stop doing:**
- Stop submitting/building **Knapsack** (entries closed, final unranked, no paid).
- Stop iterating **Token Radar model families** (v10 ABORT; value ceiling confirmed three times; only evidence-first presentation remains).
- Stop resubmitting to **races with closed entries** (BTC Ledger) and stop reading a dev rank as if it predicted the final (4 documented dev-vs-live failures).
- Stop using **retired rules as gates**: cap 3, R1 top-500 (unless a bounty's own official RULES impose it), "2 regresi = STOP", "race 1x" (except where the bounty's own rules cap submissions), and "submit tanpa lapor".
- Stop treating **placed** or a **dev-paid rank** as paid; paid requires `verify-result` matching escrow plus a final rank inside `paidPlaces`, or a non-null payout.
- Stop **double-dispatching** a builder/finisher when one is already running (check `subagent.list` + locks first).
- Stop burning quota on entries that fail the A/B gate just to "use the quota".
- Stop asking Dizella for confirmation on a safety flag before checking for a clean `work_dir` alternative (latest EKSEKUSI LANGSUNG rule, 10 Des 23:55); real security exceptions still escalate.

**What memory cannot determine (verify live before acting):** the current time and whether Moon/other 12 Dec deadlines already passed; the final state of Baccarat v3 (a submit was pending, no result recorded); the current rank of every blind entry (boards hidden); the SubQ demo output; and today's exact remaining quota per bounty. Do not act on any of these from memory alone.