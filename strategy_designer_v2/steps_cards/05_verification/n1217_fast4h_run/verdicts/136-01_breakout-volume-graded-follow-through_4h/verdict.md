---
plan: 136-01_breakout-volume-graded-follow-through_4h
idea: 136-01_breakout-volume-graded-follow-through
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of OLS slope of excess 3-bar return on forecast (pooled): 6.98819; OLS slope t: 6.98819 (threshold: slope t >= 2 with supporting check to confirm; slope t <= -2 to reject)
- Supporting check: heaviest third minus lightest third mean excess return, Welch t: 6.13913, passed: True
- Counts: independent cases: 13017, cases per third: 4339
- Decided by: The slope's t is 2 or more and the heaviest third beats the lightest third with Welch t >= 2.
- Reading: Situation check: breakout = close above the max high of the 6 prior bars of the same window, expected side = sign of the raw log volume ratio (last_history_value, recomputed from volume when missing); active bars without 6 prior bars in their window are left out of the check; cases are bars with detector regime 'trending' and forecast != 0, thinned greedily to the first case in any 3 bars per coin-window, cases without a full 3-bar return in their window or without post_pipeline_value dropped; thirds are the floor(n/3) lowest and highest forecasts; the plan's minimum of 100 independent cases, if unmet, gives 'not observable'.
- Size: unusual move +0.25 % (t 4.39, the cases of one day together: 2859 days) per case over 3 bars, 0.061 of the coin's usual move (3.81 %); normal drift in its direction +0.02 %, total +0.27 %; 12728 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +4.233 on the check half (2022 onward) against +6.988 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/136-01_breakout-volume-graded-follow-through_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-01_breakout-volume-graded-follow-through_4h`
Measure: `measure.py`
