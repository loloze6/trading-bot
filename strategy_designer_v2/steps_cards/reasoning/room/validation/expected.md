# Step 3 (room): expected outcomes (written before the run, 2026-12-13 UTC)

**Purpose.** The room verdicts of step 2's hypotheses (campaign `v2test_20261213`) on the live portfolio (v8), and a
fixed check.

**Expected outcomes.**
1. **One verdict per open hypothesis**, each kept with its numbers (coin-days and shares in the falls and the rest of
   the time, points by fall and the rest of the time, each held strategy's points), rejected ones included.
2. **The place agrees with the diagnosis:** the portfolio's points by (fall, box) in `place.json` equal the diagnosis's
   `falls_by_box` (same falls, same boxes) to 1e-6 points, cell by cell (one rule, read through the comparison tool's
   own functions).
3. **The fixed check: box "falling agitated, long", position "rise without cost" -> room** (supported): the box's share
   of the portfolio's coin-days in the 5 falls is below its share the rest of the time. The night's success,
   122-02.d1 (falling agitated long; +5.31 points outside the falls, +0.45 in one fall: common/hypothesis.md), is a
   strategy of that kind. If the verdict is "no room", the rule or the place is read again before anything is built on
   it (a finding, not a fix in this test).
4. **One verdict recomputed by hand in the reading**, from `facts.json`'s `falls_by_box` rows (a hedge or both-ways
   verdict: the sum of the box's points over falls 1 to 5) or from the place's coin-day counts (rise without cost).
5. Rise with cost: always room, its bar written.

The reading (`reading.md`) says which held, with the numbers.
