---
plan: 133-03.g1.g4_deep-night-move-reverses_1h
idea: 133-03.g1.g4_deep-night-move-reverses
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: day-clustered t of the slope of excess 8-bar return on post_pipeline forecast: 0.000144125; day-clustered slope t: 3.12456 (threshold: confirm: t >= 2 with the supporting check passing; reject: t <= -2)
- Supporting check: mean excess 8-bar return in forecast direction, top fifth of |forecast|: 0.00343284, passed: True
- Counts: cases: 22062, distinct days: 3255
- Decided by: The slope's t is 3.12 (>= 2) and the top-fifth cases' mean excess return in the forecast's direction is above 0.
- Reading: Situation bars are those whose close (timestamp + 1h) falls at 01:00, 02:00 or 03:00 UTC with the forecast's sign opposite to the raw 4-bar move; cases are the 8-bar grid bars (from each window's first row) whose recorded `regime` is mean_reversion with a recorded post_pipeline_value; the coin's mean is over all its grid 8-bar returns in all windows; the slope comes from OLS with intercept and a day-clustered sandwich SE (CR1 small-sample factor), days by the bar's UTC timestamp date; the top fifth is the round(n/5) cases with the largest |forecast|.
- Size: unusual move +0.13 % (t 4.08, the cases of one day together: 3661 days) per case over 8 bars, 0.042 of the coin's usual move (3.11 %); normal drift in its direction -0.00 %, total +0.13 %; 30896 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +8.409e-05 on the check half (2022 onward) against +0.0001441 on every window
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.g1.g4_deep-night-move-reverses_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g4_deep-night-move-reverses_1h`
Measure: `measure.py`
