---
plan: 104-03_wide-three-day-fall-rebound_1d
idea: 104-03_wide-three-day-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1414 of 1414; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted 5-bar forward return on forecast: 0.00393963; slope t, cases clustered by day: 1.28196 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; at least 30 cases)
- Supporting check: forecast-weighted mean drift-adjusted 5-bar return > 0: -0.0016156, passed: False
- Counts: cases: 251, days: 123
- Decided by: The slope t lies between -2 and 2.
- Reading: The situation is rebuilt from prices (close[t] / close[t-3] - 1 < 0 inside the window, the regime detector's fall3 is not recorded) with the long side expected; active bars in a window's first 3 rows, where it cannot be computed inside the window, are left out of the check; cases are the grid bars (positions 0, 5, 10, ... of each window) with forecast > 0 and a 5-bar forward close inside the window, the coin's mean 5-bar return is taken on the same grid over all its windows, the slope is OLS with an intercept, and its t uses standard errors clustered by UTC calendar day with the usual small-sample correction.
- Size: unusual move -1.82 % (t -2.30, the cases of one day together: 291 days) per case over 5 bars, -0.172 of the coin's usual move (11.22 %); normal drift in its direction +0.54 %, total -1.28 %; 428 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.282 (not below 1), 251 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-03_wide-three-day-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-03_wide-three-day-fall-rebound_1d`
Measure: `measure.py`
