# The regime replay (night of 2026-11-30 to 12-01): the 466 past ideas on the merged workflow, their records kept (written before the run)

**The operator (2026-11-30):** "I would like that we use the night for these reruns ... the same setup as last night
(almost all mechanical), split per session, to have all in the morning. This time we must keep the data (it is a pity
we lost a night of work just because a session closed)."

## Purpose
**Per regime, how many of the past ideas pay now, against before?** "Before": the old rule, scored on the calendar
(45 of 466). "Last night": the new regime, scored on the calendar (25). "Now" is the workflow as merged today: the new
regime built into the config (B23), step 4 writing the regime's measures, step 6 scoring a strategy on the days of
its regime (A18). Only 15 books have that last score (8 pay). This run gives it for the 466 daily ideas.

## How (`topics/57_review/regime_retest/retest.py --replay`; no model call)
- Each idea: its stored plan and config with the new regime built in (as on 2026-11-29, proven then), step 4, step 6.
  Same coins and windows as its own run.
- **Step 5 is not run:** the stored criteria carry the old rule (`REGIME_RETEST_RUN.md`). It is run later on the kept
  records, once the regime's contract is built (branch `regime-contract`: the regime written in the record, read by
  step 5): the engine, the long part, is not rerun for it.
- **The data is kept:** each idea's whole record with its plan and config, packed in one file
  (`replay_records/<run>__<idea>.tar.gz`, about 1.6 MB), pushed on the session's own branch (`regime-replay-sK`; data
  branches, not merged into the working branch); and one small file per idea (`replay/<run>__<idea>.json`: step 6's
  full result, the regime's measures), collected on the working branch.
- Order: night 11 first, then back in time, shared round-robin between 16 sessions.
- WHY THIS CANNOT LEAK: as on 2026-11-29 (the regime components read closes up to the bar's own; steps 4 and 6
  unchanged; each run's own research coins).
- Proof before launch: one idea run by the tool on the merged tree (334 s; its record packed in 1.6 MB; step 6's
  result holds the days of the regime and its periods).

## Expected outcomes
| # | Outcome | Shown by |
|---|---|---|
| P1 | Scoring on the regime's days brings back what the new regime lost | about as many ideas pay as before (45), or more |
| P2 | It brings back a part | between 25 and 45 |
| P3 | It changes who pays more than how many | the count near last night's, with other ideas |
Read per regime, and by which check fails. Known limits written first: step 5 is not in this reading; the 13
four-hour ideas are left out; several ideas are the same book (seen on 2026-11-30).

## Reading
(2026-12-01, about 05:20 Paris; `topics/57_review/regime_retest/replay/` (one file per idea), `read_replay.py`,
`read_replay.md`; 16 sessions, no model call in the measure)

**466 of 466 ideas replayed, 0 failed** (2 printed NOT RUN in one container and ran in another). **The data is kept:**
466 packed records (about 1.6 MB each) on the data branches `regime-replay-s1` to `s16` (the two folders' counts equal
on every branch; three containers restarted during the night and lost nothing), and the 466 small result files on the
working branch.

**Outcome: P1, and beyond it: 78 ideas pay now, against 45 before and 25 on the night of 2026-11-29.**

| Ideas naming | Ideas | Paid before (old rule, calendar) | New regime, calendar (11-29) | **Now (new regime, days of the regime)** | ... of which paid before | ... new |
|---|---|---|---|---|---|---|
| **all** | 466 | 45 | 25 | **78** | 29 | 49 |
| falling | 57 | 9 | 9 | 9 | 5 | 4 |
| falling agitated | 100 | 15 | 1 | 10 | 8 | 2 |
| falling calm | 64 | 1 | 0 | 8 | 1 | 7 |
| choppy | 58 | 0 | 1 | 2 | 0 | 2 |
| choppy agitated | 49 | 0 | 3 | 5 | 0 | 5 |
| **choppy calm** | 39 | 0 | 1 | **21** | 0 | 21 |
| rising | 18 | 7 | 4 | 9 | 7 | 2 |
| rising agitated | 9 | 0 | 0 | 1 | 0 | 1 |
| rising calm | 16 | 4 | 2 | 6 | 4 | 2 |
| agitated (no trend) | 32 | 5 | 1 | 0 | 0 | 0 |
| calm (no trend) | 24 | 4 | 3 | 7 | 4 | 3 |
By trend: falling (all kinds) 25 → 10 → 27; choppy 0 → 5 → 28; rising 11 → 6 → 16. A trend alone 16 → 14 → 20; an
agitation (alone or with a trend) 29 → 11 → 58.

- **49 of the 78 are new** (they did not pay under the old rule); 16 that paid before do not now (15 of them fail
  Calmar, 8 "Sharpe minus holding's").
- **The largest move is choppy calm: 0 → 21 of 39.** Its days are 13 % of the coins' days. Median Sharpe of the group
  0.35 → 0.45 → 0.84, Calmar 0.12 → 0.27 → 0.80.
- **Most ideas still fail:** 388 of 466. Calmar fails for 381, "Sharpe minus holding's" for 301; 176 fail four checks.
  The medians of all 466 are low (Sharpe 0.17, Calmar 0.00).
- The 78 are 73 distinct books by their numbers (some ideas are the same book).

## Step back
**What does it show?** Scoring a strategy on the days of its regime changes the count far more than the regime's rule
did: 25 → 78 with the same backtests' logic, and the gain sits where the regime is narrow (choppy calm 13 % of days,
falling agitated 10 %, choppy agitated 8 %). Two readings are possible and this run cannot separate them:
- the old scoring hid specialists that are good where they act (what topic 58 argued);
- the new scoring is generous to a narrow regime: a "year" is 365 days of the regime gathered over many calendar
  years and few coins a day, so a yearly return and a Calmar on that chain are not what a calendar year would give.
**What decides between them is not step 6 but the portfolio:** do these books, added to the candidates, raise the
portfolio's result on calendar days (its weak windows: w18, w28, w30, w32 by the analysis built tonight)? And step 5:
are these ideas real under the new rule (no verdict in this run)?

**What one change would a practitioner make?** Not a new run of ideas yet. Next, on the kept records and with no
engine time: (1) the regime's columns written on the 466 records (the contract's command) and a fresh step 5 for the
78 that pay (about 0.21 USD each by the contract's proof: about 16 USD), not for all 466; (2) the confirmed ones run
on the common data (25 coins) to enter the portfolio's candidates, then the portfolio rebuilt and its analysis read.

**Untested / limits:** step 5 (none here); the common record of these books (they ran on their own run's coins only);
the 13 four-hour ideas; "choppy calm 21" not examined book by book (are they one family?).
