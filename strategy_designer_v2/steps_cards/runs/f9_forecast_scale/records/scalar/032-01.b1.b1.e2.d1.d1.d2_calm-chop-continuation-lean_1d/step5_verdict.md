---
plan: 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d
idea: 032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of drift-removed next 7-bar return on scaled_move post_pipeline_value: 0.000957751; t of the OLS slope: 4.18861 (threshold: confirm if t >= 2 (with supporting check passing); reject if t <= -2)
- Supporting check: mean drift-removed 7-bar return in forecast direction, before costs: 0.0110805, passed: True
- Counts: active grid bars across all coins and windows: 3513
- Decided by: The slope's t is 2 or more and the mean directional drift-removed return is above 0.
- Reading: Situation checked on active bars with at least 30 earlier bars in their window (ER and r30 recomputed from closes, side = sign of the recorded raw scaled_move, i.e. of r7, continuation expected); drift is the coin's mean 7-bar return on the 7-bar grid of all its windows; the slope t is the OLS t of drift-removed return on post_pipeline_value; the plan's minimum of 40 active grid bars is treated as a minimum count (not observable if unmet).
- Size: unusual move +1.10 % (t 3.14, the cases of one day together: 1862 days) per case over 7 bars, 0.068 of the coin's usual move (14.63 %); normal drift in its direction -0.04 %, total +1.07 %; 5360 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/../../../../../tmp/f9/scalar/steps/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d.md`
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/night7c_chopreversal_run/common/backtests/032-01.b1.b1.e2.d1.d1.d2_calm-chop-continuation-lean_1d`
Measure: `measure.py`
