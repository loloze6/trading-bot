---
plan: 124-03_few-sessions-fall-rebound_1d
idea: 124-03_few-sessions-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1416 of 1416; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of excess 5-day return on forecast (regime grid, forecast > 0): -0.000963639; OLS slope t: -1.0528 (threshold: confirm if slope t >= +2 (with supporting check), reject if slope t <= -2, else inconclusive; at least 60 cases)
- Supporting check: top-third mean excess 5-day return minus all regime grid points' mean (> 0): 0.00284896, passed: True
- Counts: grid cases with a forecast above 0: 279, regime grid points: 538, top-third cases: 93
- Decided by: Slope t between -2 and +2: the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -1.053 (below 1), 93 cases (30 needed).
- Reading: Top third = cases whose forecast is at or above the 2/3 quantile of the forecasts of the regime grid cases with forecast > 0; the coin's mean 5-day return is taken on the non-overlapping grid of all its windows; the plan's 'fewer than 60 cases' rule is reported as not observable, per the workflow's minimum-count rule.
- Size: unusual move +0.36 % (t 0.61, the cases of one day together: 266 days) per case over 5 bars, 0.030 of the coin's usual move (11.59 %); normal drift in its direction +0.38 %, total +0.74 %; 363 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.053 (below 1), 93 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/124-03_few-sessions-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/124-03_few-sessions-fall-rebound_1d`
Measure: `measure.py`
