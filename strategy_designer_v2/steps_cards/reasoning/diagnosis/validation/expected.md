# Step 1 (diagnosis, code part) under the new layer: expected outcomes (written before the run, 2026-12-13 UTC)

**Purpose.** The rebuilt layer (decided 2026-12-13) reuses step 1's facts unchanged. Prove it: rerun the diagnosis
set's 16 comparisons (code only, no model call: `helper/facts.py`, the same `run_set` and `facts_md` as `diagnose.py`)
on the live portfolio (v8, `trading-bot/portfolios/v8_24coins/portfolio.json`), after the night's merges (phase D, c1,
c2c, c3), as campaign `v2test_20261213`, and compare with `fourth_20261211_run/facts.json`.

**Expected outcomes.**
1. **Equal (the most likely):** 16 of 16 comparisons ran; every specification and every result in `facts.json` equals
   the fourth campaign's, key by key and number by number; `facts.md` equal. Reason: v8's books, their common records
   and the coins' daily files are not changed by the merges (they add new books and versions, not v8's).
2. **Equal but for named differences:** some cells differ; each is named (comparison, key, old, new) with its cause
   (e.g. a record or a daily file a merge changed).
3. **A comparison fails:** named with its error.

The reading (`reading.md`) says which happened.
