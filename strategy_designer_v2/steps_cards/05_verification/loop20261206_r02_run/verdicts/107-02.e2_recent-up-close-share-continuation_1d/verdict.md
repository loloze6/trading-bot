---
plan: 107-02.e2_recent-up-close-share-continuation_1d
idea: 107-02.e2_recent-up-close-share-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1795 of 1795; 90 % needed).
Evidence:
- Main measure: OLS slope of next-10-bar return minus coin's mean 10-bar return on forecast, grid bars in rising calm regime: 0.000787274; slope t, day-clustered: 0.532758 (threshold: confirm t >= 2 (with supporting slope > 0), reject t <= -2, on at least 100 grid cases)
- Supporting check: forecast slope with past 10-bar return added (must be > 0): -0.000483834, passed: False
- Counts: grid cases in the regime: 299, days of the grid cases: 133, grid cases with past 10-bar return: 264
- Decided by: Main slope t lies between -2 and 2 on at least 100 grid cases. No effect (common/verdicts.md): t in the idea's direction +0.533 (below 1), 133 cases (30 needed).
- Reading: Bars of the situation are bars whose raw 10-bar up-close share (recorded, else recomputed from closes inside the window) is above 0 with a positive forecast; grid cases are rising-calm grid bars with a non-missing forecast (zero forecasts included) and a 10-bar forward return inside the window; holding is the coin's mean return over every window's non-overlapping 10-bar grid; the t uses standard errors clustered by UTC day (each day's cases summed into one); the supporting regression uses grid cases with a full 10-bar past return inside the window.
- Size: unusual move +1.15 % (t 0.81, the cases of one day together: 182 days) per case over 10 bars, 0.058 of the coin's usual move (16.91 %); normal drift in its direction +1.73 %, total +2.89 %; 247 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.533 (below 1), 133 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-02.e2_recent-up-close-share-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2_recent-up-close-share-continuation_1d`
Measure: `measure.py`
