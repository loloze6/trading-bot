---
plan: 133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d
idea: 133-03.e2.e1.e1_unusual-up-volume-share-short-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1453 of 1453; 90 % needed).
Evidence:
- Main measure: slope of 3-day excess return (return minus coin drift) on forecast, rising-calm grid points: 0.00144819; OLS slope t, clustered by day: 2.41742 (threshold: confirm: slope t >= 2 with supporting check passed; reject: slope t <= -2; else inconclusive)
- Supporting check: mean 3-day excess return on grid points with forecast > 0: 0.00932642, passed: True
- Counts: grid points with forecast > 0 inside the regime: 472, grid points inside the regime: 1037, days the grid points fall on: 458
- Decided by: The slope's t is 2 or more and the mean excess return on forecast > 0 grid points is above 0.
- Reading: Situation bars are bars whose raw upvol_shift value is above 0 with a positive forecast, and a missing raw value on an active bar counts as disagreement; the drift is each coin's mean 3-bar return over the grid points of all its windows, regardless of regime; the regression uses every rising-calm grid point (forecast 0 included) with an intercept, and its t is clustered by calendar day; the plan's 'fewer than 100 positive-forecast grid points' rule is reported as 'not observable'.
- Size: unusual move +1.11 % (t 2.00, the cases of one day together: 313 days) per case over 3 bars, 0.122 of the coin's usual move (8.91 %); normal drift in its direction +0.54 %, total +1.65 %; 427 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0004926 on the check half (2022 onward) against +0.001448 on every window
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e1.e1_unusual-up-volume-share-short-lift_1d`
Measure: `measure.py`
