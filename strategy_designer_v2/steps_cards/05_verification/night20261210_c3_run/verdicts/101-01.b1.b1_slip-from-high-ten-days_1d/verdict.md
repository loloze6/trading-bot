---
plan: 101-01.b1.b1_slip-from-high-ten-days_1d
idea: 101-01.b1.b1_slip-from-high-ten-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3342 of 3342; 90 % needed).
Evidence:
- Main measure: OLS slope of y (10-bar return minus coin's mean 10-bar return) on x = -forecast: -0.00103961; OLS slope t: -0.860938 (threshold: confirm: slope t <= -2 with supporting check; reject: slope t >= +2; otherwise inconclusive; at least 30 grid cases)
- Supporting check: mean y among cases with x above median x below 0: -0.00947677, passed: True
- Counts: independent grid cases: 313, cases with x above median: 156
- Decided by: Slope t lies between -2 and +2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.861 (below 1), 156 cases (30 needed).
- Reading: Cases are grid bars (positions 0,10,20,... of each window) with a 10-bar forward close inside the window; the coin's mean 10-bar return uses the same grid over all its windows pooled; the plan's 'fewer than 30 independent grid cases' is applied as the minimum count (not observable); median split uses x strictly above the median.
- Size: unusual move -0.06 % (t -0.06, the cases of one day together: 261 days) per case over 10 bars, 0.001 of the coin's usual move (16.88 %); normal drift in its direction -1.69 %, total -1.75 %; 391 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.861 (below 1), 156 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/101-01.b1.b1_slip-from-high-ten-days_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-01.b1.b1_slip-from-high-ten-days_1d`
Measure: `measure.py`
