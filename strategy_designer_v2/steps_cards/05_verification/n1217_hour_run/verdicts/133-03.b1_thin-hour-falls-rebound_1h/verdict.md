---
plan: 133-03.b1_thin-hour-falls-rebound_1h
idea: 133-03.b1_thin-hour-falls-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 4-bar return on forecast, non-overlapping grid, coins pooled: 9.41229e-05; OLS slope t: 10.679 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: forecast-weighted mean excess 4-bar return on cells with forecast > 0: 0.000865817, passed: True
- Counts: grid cells with a forecast above 0: 85382, grid cells: 172460
- Decided by: The slope is positive with t >= 2 and the forecast-weighted mean excess return on cells with forecast > 0 is above 0.
- Reading: The grid is positions 0, 4, 8, ... of each window with a 4-bar return inside the window; the coin's mean is the mean 4-bar return over all its grid cells in all windows; the slope's t is the OLS (with intercept) t over all grid cells, forecast 0 included; the plan's minimum of 500 cells is applied as 'not observable'.
- Size: unusual move +0.05 % (t 2.85, the cases of one day together: 3850 days) per case over 4 bars, 0.020 of the coin's usual move (2.24 %); normal drift in its direction +0.03 %, total +0.07 %; 100127 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +5.124e-05 on the check half (2022 onward) against +9.412e-05 on every window
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.b1_thin-hour-falls-rebound_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.b1_thin-hour-falls-rebound_1h`
Measure: `measure.py`
