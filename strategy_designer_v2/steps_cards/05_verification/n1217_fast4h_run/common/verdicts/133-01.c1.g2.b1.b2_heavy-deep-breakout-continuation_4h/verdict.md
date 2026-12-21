---
plan: 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation_4h
idea: 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move after each bet (return from signal close minus coin's normal 3-bar drift), day-clustered t: 0.00254265; day-clustered t of the mean: 3.5807 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases on 60 distinct days)
- Supporting check: OLS slope of unusual move on forecast: 0.000732881, passed: True
- Counts: cases: 15022, distinct days: 2873
- Decided by: The mean unusual move is above 0 with t >= 2 and the slope on the forecast is above 0.
- Reading: A case is a long or short bet (forecast rise of >= 2 points from its lowest level on its side since the last bet), the first one in each 3-bar grid cell counted from each window's first row, with its move taken from that signal bar's close (dropped if the window ends within 3 bars), drift is the coin's mean 3-bar return on the same grid over all its windows, t is day-clustered (deviations summed per UTC day, D/(D-1) correction), and the slope is OLS of the move on the signal bar's forecast.
- Size: unusual move +0.25 % (t 3.58, the cases of one day together: 2873 days) per case over 3 bars, 0.065 of the coin's usual move (3.83 %); normal drift in its direction +0.09 %, total +0.34 %; 15022 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/common/backtests/133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation_4h`
Measure: `measure.py`
