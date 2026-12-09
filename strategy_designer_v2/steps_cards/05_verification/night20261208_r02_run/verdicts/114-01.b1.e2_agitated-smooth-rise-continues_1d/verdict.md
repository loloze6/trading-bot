---
plan: 114-01.b1.e2_agitated-smooth-rise-continues_1d
idea: 114-01.b1.e2_agitated-smooth-rise-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (4745 of 4745; 90 % needed).
Evidence:
- Main measure: least-squares slope of 14-bar excess return on forecast, agitated grid cases: 0.000223988; t of slope, day-clustered: 0.133013 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2)
- Supporting check: mean excess return of top-third-forecast cases > 0: 0.00734305, passed: True
- Counts: grid cases: 639, distinct days: 178, grid cases with positive forecast: 329
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.133 (below 1), 329 cases (30 needed).
- Reading: Cases are the bars at positions 0, 14, 28, ... of each window that are agitated, have a forecast, and have a 14-bar forward return inside the window. The coin's mean 14-bar return is taken over the same non-overlapping grid of all its windows, every regime included. The slope comes from OLS with an intercept, and its t uses day-clustered (CR1) standard errors. The top third is the ceil(n/3) cases with the largest forecasts, with ties broken in record order. A minimum count that is not reached gives 'not observable'.
- Size: unusual move +0.65 % (t 0.52, the cases of one day together: 264 days) per case over 14 bars, 0.026 of the coin's usual move (19.53 %); normal drift in its direction +2.01 %, total +2.66 %; 363 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.133 (below 1), 329 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.e2_agitated-smooth-rise-continues_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e2_agitated-smooth-rise-continues_1d`
Measure: `measure.py`
