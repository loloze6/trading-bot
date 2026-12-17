---
plan: 135-01_heavy-volume-fall-rebounds_1h
idea: 135-01_heavy-volume-fall-rebounds
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of drift-adjusted 48-bar forward return on forecast (forecast > 0 cases): 0.000639494; slope t, day-clustered: 2.517 (threshold: confirm: slope t >= 2 and top-third mean > 0; reject: slope t <= -2; both need at least 200 cases on at least 100 days)
- Supporting check: mean drift-adjusted 48-bar return of top third by forecast: 0.00506366, passed: True
- Counts: cases: 7206, days: 1820
- Decided by: The slope's t is 2 or more and the top-third mean is above 0, with at least 200 cases on at least 100 days.
- Reading: Several readings were taken literally: the regression pools all coins' cases on the grid of rows 0, 48, 96 ... of each window; each coin's drift is the mean 48-bar return over its whole grid in all windows; the slope's standard error is clustered by UTC day, with the G/(G-1) factor; the top third is the n//3 cases with the highest forecast.
- Size: unusual move +0.18 % (t 1.15, the cases of one day together: 2619 days) per case over 48 bars, 0.022 of the coin's usual move (8.19 %); normal drift in its direction +0.31 %, total +0.49 %; 11913 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.000581 on the check half (2022 onward) against +0.0006395 on every window
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/135-01_heavy-volume-fall-rebounds_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01_heavy-volume-fall-rebounds_1h`
Measure: `measure.py`
