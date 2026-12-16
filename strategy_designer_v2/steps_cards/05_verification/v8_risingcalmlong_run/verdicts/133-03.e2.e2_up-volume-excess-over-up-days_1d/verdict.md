---
plan: 133-03.e2.e2_up-volume-excess-over-up-days_1d
idea: 133-03.e2.e2_up-volume-excess-over-up-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1597 of 1597; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on forecast (forecast >= 0, in-regime grid cases): 0.00250653; day-clustered t of the slope: 1.37656 (threshold: confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean 10-bar excess return of in-regime grid cases with forecast > 2 is above 0: 0.0305994, passed: True
- Counts: in-regime grid cases: 301, distinct days: 132, in-regime grid cases with forecast above 2: 129
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are rising-calm bars on each window's 0,10,20,... grid with a full 10-bar forward return in the window and forecast >= 0; the coin's mean is the mean of all its grid 10-bar returns over all windows; the slope is OLS with intercept and its t uses day-clustered errors (per-day sums of score, G/(G-1) correction).
- Size: unusual move +3.73 % (t 2.61, the cases of one day together: 204 days) per case over 10 bars, 0.230 of the coin's usual move (17.10 %); normal drift in its direction +1.80 %, total +5.53 %; 251 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.377 (not below 1), 129 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e2_up-volume-excess-over-up-days_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e2_up-volume-excess-over-up-days_1d`
Measure: `measure.py`
