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
