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
(after the run)
