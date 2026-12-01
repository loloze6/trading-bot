---
plan: 067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d
idea: 067-02.b1.b1.d3_calm-choppy-month-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4207 of 4207; 90 % needed).
Evidence:
- Main measure: slope of 7-bar excess return on forecast (non-overlapping grid, choppy calm): 0.00114804; OLS slope t, day-clustered: 2.47718 (threshold: slope t >= 2 confirms (with both sides passing), t <= -2 rejects; at least 100 cases on 60 days, 30 per side)
- Supporting check: mean excess 7-bar return on long cases (value; short mean = -0.018108) must be >0 / <0: 0.00823151, passed: True
- Counts: cases: 586, days: 190, long cases: 323, short cases: 263
- Decided by: The slope's t is 2 or more with enough cases and days, and both sides pass the check.
- Reading: Criterion cases are grid bars with non-zero forecast that the record's regime columns mark choppy and calm (the plan's profile added by code), the coin's mean 7-bar return is over all its grid bars in all windows, the slope's t uses day-clustered standard errors, and the plan's fewer-than-100/30-per-side/60-day minimums are treated as 'not observable'; the situation check uses the recorded raw 30-bar return (recomputed from closes where missing) and leaves out active bars where neither is available.
- Size: unusual move +1.71 % (t 2.83, the cases of one day together: 375 days) per case over 7 bars, 0.118 of the coin's usual move (12.93 %); normal drift in its direction +0.08 %, total +1.79 %; 568 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.001101 on the check folds against +0.001148 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_chopmonth_run/plans/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopmonth_run/backtests/067-02.b1.b1.d3_calm-choppy-month-rise-continues_1d`
Measure: `measure.py`
