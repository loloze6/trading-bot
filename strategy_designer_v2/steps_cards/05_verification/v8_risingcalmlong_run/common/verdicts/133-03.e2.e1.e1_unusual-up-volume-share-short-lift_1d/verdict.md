---
plan: 133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d
idea: 133-03.e2.e1.e1_unusual-up-volume-share-short-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2240 of 2240; 90 % needed).
Evidence:
- Main measure: slope of 3-day excess return (return minus coin drift) on forecast, rising-calm grid points: 0.00100676; OLS slope t, clustered by day: 2.04405 (threshold: confirm: slope t >= 2 with supporting check passed; reject: slope t <= -2; else inconclusive)
- Supporting check: mean 3-day excess return on grid points with forecast > 0: 0.00311761, passed: True
- Counts: grid points with forecast > 0 inside the regime: 727, grid points inside the regime: 1641, days the grid points fall on: 573
- Decided by: The slope's t is 2 or more and the mean excess return on forecast > 0 grid points is above 0.
- Reading: Situation bars are bars whose raw upvol_shift value is above 0 with a positive forecast, and a missing raw value on an active bar counts as disagreement; the drift is each coin's mean 3-bar return over the grid points of all its windows, regardless of regime; the regression uses every rising-calm grid point (forecast 0 included) with an intercept, and its t is clustered by calendar day; the plan's 'fewer than 100 positive-forecast grid points' rule is reported as 'not observable'.
- Size: unusual move +0.51 % (t 1.17, the cases of one day together: 436 days) per case over 3 bars, 0.054 of the coin's usual move (8.81 %); normal drift in its direction +0.47 %, total +0.98 %; 648 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d`
Measure: `measure.py`
