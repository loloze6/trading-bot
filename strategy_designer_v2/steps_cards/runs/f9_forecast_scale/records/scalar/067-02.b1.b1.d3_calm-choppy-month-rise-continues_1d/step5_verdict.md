---
plan: 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d
idea: 067-02.b1.b1.d3_calm-choppy-month-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (5623 of 5623; 90 % needed).
Evidence:
- Main measure: slope of 7-bar excess return on forecast (non-overlapping grid, choppy calm): 0.00124934; OLS slope t, day-clustered: 2.20086 (threshold: slope t >= 2 confirms (with both sides passing), t <= -2 rejects; at least 100 cases on 60 days, 30 per side)
- Supporting check: mean excess 7-bar return on long cases (value; short mean = -0.016707) must be >0 / <0: 0.0104115, passed: True
- Counts: cases: 779, days: 260, long cases: 433, short cases: 346
- Decided by: The slope's t is 2 or more with enough cases and days, and both sides pass the check.
- Reading: Criterion cases are grid bars with non-zero forecast that the record's regime columns mark choppy and calm (the plan's profile added by code), the coin's mean 7-bar return is over all its grid bars in all windows, the slope's t uses day-clustered standard errors, and the plan's fewer-than-100/30-per-side/60-day minimums are treated as 'not observable'; the situation check uses the recorded raw 30-bar return (recomputed from closes where missing) and leaves out active bars where neither is available.
- Size: unusual move +1.56 % (t 2.49, the cases of one day together: 478 days) per case over 7 bars, 0.107 of the coin's usual move (14.09 %); normal drift in its direction +0.09 %, total +1.65 %; 753 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/../../../../../tmp/f9/scalar/steps/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/replay_night9_chopmonth_run/common/backtests/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d`
Measure: `measure.py`
