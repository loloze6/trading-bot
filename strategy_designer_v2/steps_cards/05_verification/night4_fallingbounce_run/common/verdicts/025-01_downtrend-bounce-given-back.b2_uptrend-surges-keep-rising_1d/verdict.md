---
plan: 025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising_1d
idea: 025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of excess 5-bar forward return on forecast, cells with forecast > 0, coins pooled: 0.0031609; OLS slope t: 7.27273 (threshold: confirm if t >= 2 (with the supporting check), reject if t <= -2, at least 30 cells with forecast above 0)
- Supporting check: mean excess 5-bar return on cells with forecast >= 5 above 0: 0.0336728, passed: True
- Counts: grid cells with forecast above 0: 2566, grid cells with forecast 5 or more: 883
- Decided by: The slope's t is 2 or more and the mean excess 5-bar return on cells with forecast 5 or more is above 0, with at least 30 cells.
- Reading: The 90-day return is recomputed from closes inside each window where 90 prior bars exist, otherwise the recorded regime 'trending' (the detector's ret90 >= 0 decision) is used; the up-day is last_history_value > 0; the coin's mean 5-bar return is the mean over all grid cells of all its windows; the slope and t come from ordinary least squares of excess return on forecast over all pooled cells with forecast > 0; with no cell at forecast 5 or more the supporting check counts as failed.
- Size: unusual move +0.71 % (t 1.57, the cases of one day together: 1321 days) per case over 5 bars, 0.054 of the coin's usual move (12.26 %); normal drift in its direction +0.77 %, total +1.48 %; 3603 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising_1d.md`
Record: `steps_cards/04_backtest/night4_fallingbounce_run/common/backtests/025-01_downtrend-bounce-given-back.b2_uptrend-surges-keep-rising_1d`
Measure: `measure.py`
