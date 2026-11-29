---
plan: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d
idea: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 3-bar excess forward return on rise5 forecast (grid cases with forecast > 0): 0.000495178; OLS t of the slope: 2.94345 (threshold: confirm: slope > 0 with t >= 2.0 and supporting check passes; reject: slope < 0 with t <= -2.0)
- Supporting check: forecast-weighted mean excess 3-bar return > 0: 0.00356604, passed: True
- Counts: grid cases with a positive forecast: 6009
- Decided by: The slope is positive with t >= 2.0 and the forecast-weighted mean excess return is above 0.
- Reading: Grid cases are bars at positions 0, 3, 6, ... of each window with forecast > 0 and a 3-bar forward return inside the window; the drift is the coin's mean 3-bar return on that grid over all its windows; the slope is an OLS regression with intercept, t = slope / its standard error.
- Size: unusual move +0.15 % (t 0.68, the cases of one day together: 1640 days) per case over 3 bars, 0.018 of the coin's usual move (8.40 %); normal drift in its direction +0.33 %, total +0.49 %; 5560 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g2_five-day-rise-continues_1d`
Measure: `measure.py`
