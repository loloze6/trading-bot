---
plan: 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d
idea: 067-02.b1.b1.d3_calm-choppy-month-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4230 of 4230; 90 % needed).
Evidence:
- Main measure: slope of 7-bar excess return on forecast (non-overlapping grid, choppy calm): 0.00130383; OLS slope t, day-clustered: 2.1456 (threshold: slope t >= 2 confirms (with both sides passing), t <= -2 rejects; at least 100 cases on 60 days, 30 per side)
- Supporting check: mean excess 7-bar return on long cases (value; short mean = -0.018219) must be >0 / <0: 0.0116223, passed: True
- Counts: cases: 586, days: 223, long cases: 337, short cases: 249
- Decided by: The slope's t is 2 or more with enough cases and days, and both sides pass the check.
- Reading: Criterion cases are grid bars with non-zero forecast that the record's regime columns mark choppy and calm (the plan's profile added by code), the coin's mean 7-bar return is over all its grid bars in all windows, the slope's t uses day-clustered standard errors, and the plan's fewer-than-100/30-per-side/60-day minimums are treated as 'not observable'; the situation check uses the recorded raw 30-bar return (recomputed from closes where missing) and leaves out active bars where neither is available.
- Size: unusual move +1.96 % (t 3.05, the cases of one day together: 395 days) per case over 7 bars, 0.135 of the coin's usual move (12.91 %); normal drift in its direction +0.03 %, total +1.99 %; 560 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopmonth_run/common/backtests/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d`
Measure: `measure.py`
