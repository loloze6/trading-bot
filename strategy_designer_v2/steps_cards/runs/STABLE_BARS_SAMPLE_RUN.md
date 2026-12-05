# Stable bars: a sample of the common records rerun (2026-12-05)

## Purpose and expected outcome (written before the run)
**Purpose:** the operator (2026-12-05, "can we just rerun a couple of them, 74 hours is a lot"): instead of rerunning
the 294 common records not yet rerun under stable bars (topic 62), rerun a sample and see how often a record's verdict
changes.

**The sample** (`stable_bars_sample/keys.json`, 12 register keys):
- the 2 books the rules would let in if they chose again (`topic62_stable_bars_build/v15_select_now.json`): the
  second 026-04 (…heavy-weekend-extends-week, 1h) and 034-01.b2.b1;
- 10 drawn at random (`random.Random(20261205).sample`) from the other records, those already rerun (v14's 17) left
  out.

**How:** as `TOPIC62_STABLE_BARS_BUILD_RUN.md`, "The rerun": each stored record moved aside (outside git), then
`common_record.py --register --keys-file stable_bars_sample/keys.json --shard i/2`, then
`topic62_stable_bars_build/books_before_after.py`'s table.

**Expected:** more coin-windows on the books with a regime naming the agitation, the same verdicts in most books
(v14's 17: 1 verdict changed). Reading: 0 or 1 change of step 5 or step 6 in the 12: the stored records are kept and
no full rerun is proposed; more: rerun only the books near the portfolio's choice.

## Result
12 of 12 records rerun (2 shards, then the last 2 records one each after the 2-hour limit stopped a shard); table in
`stable_bars_sample/books_before_after.json`.

| | Count |
|---|---|
| step 5 or step 6 changed | **1 of 12**: 034-01.b2.b1 (confirmed → inconclusive, profitable enough → not; Sharpe 1.02 → 0.84; coin-windows 302 → 391) |
| unchanged | 11 (Sharpe within ±0.07, except 031-01.g1.g1.d2: 0.66 → 0.51, still not profitable) |
| more coin-windows | 11 of 12 (+2 to +89; the largest on the books whose regime names the agitation, as expected) |

**Which outcome happened:** "0 or 1 change": the stored records are kept and no full rerun is proposed. The one change
is on one of the two books the rules would let in (`v15_select_now.json`): under stable bars it no longer passes step 5
or step 6, so a re-selection on the new records would not take it. The other one (026-04 …extends-week, 1h) keeps its
verdicts.

**Next:** the version rule (step 10, 2026-12-05) builds the next version from these records when `update.py` runs; no
full rerun of the 294.
