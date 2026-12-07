---
plan: 110-01.e1_aged-falling-agitated-rebound_1d
idea: 110-01.e1_aged-falling-agitated-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1709 of 1709; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-day return (vs coin's mean 5-day return) on forecast, in-regime non-overlapping grid bars: 0.000167105; OLS slope t: 0.130225 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 50 independent in-regime grid cases)
- Supporting check: none
- Counts: independent in-regime grid cases: 328
- Decided by: The slope's t lies between -2 and 2 (t = 0.13, n = 328). No effect (common/verdicts.md): t in the idea's direction +0.130 (below 1), 328 cases (30 needed).
- Reading: In-regime means regime_trend == 'falling' and regime_agitation == 'agitated' at the grid bar; the grid is positions 0,5,10,... of each window with the full 5-bar return inside the window; the coin's mean 5-day return uses the same grid over all its windows; the regression is OLS with an intercept and its slope t uses n-2 degrees of freedom; the plan's fewer-than-50-cases rule is applied as the minimum count (not observable).
- Size: unusual move -0.08 % (t -0.07, the cases of one day together: 77 days) per case over 5 bars, 0.001 of the coin's usual move (11.46 %); normal drift in its direction +0.61 %, total +0.53 %; 96 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.130 (below 1), 328 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/110-01.e1_aged-falling-agitated-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01.e1_aged-falling-agitated-rebound_1d`
Measure: `measure.py`
