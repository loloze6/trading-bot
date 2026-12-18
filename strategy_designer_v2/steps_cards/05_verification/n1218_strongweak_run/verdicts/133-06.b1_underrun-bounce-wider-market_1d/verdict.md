---
plan: 133-06.b1_underrun-bounce-wider-market_1d
idea: 133-06.b1_underrun-bounce-wider-market
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean drift-adjusted 2-bar return (positive-forecast grid bars): 0.00160921; t of the weighted mean, cases of each day summed: 0.877953 (threshold: confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2)
- Supporting check: mean drift-adjusted 2-bar return, top third minus bottom third of positive forecasts: 0.00372524, passed: True
- Counts: positive-forecast grid cases: 7855, distinct days: 1689
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.878 (below 1), 7855 cases (30 needed).
- Reading: Grid = positions 0,2,4,... of each window, drift = the coin's mean 2-bar return on that grid over all its windows, t = weighted mean over its day-clustered standard error (per-day sums of weight x deviation from the weighted mean, D/(D-1) correction), thirds = the n//3 lowest and n//3 highest positive forecasts by rank with unweighted means, a day = the UTC calendar date of the case's bar, and the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow.
- Size: unusual move +0.08 % (t 0.55, the cases of one day together: 3112 days) per case over 2 bars, 0.011 of the coin's usual move (7.59 %); normal drift in its direction +0.26 %, total +0.34 %; 8756 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.878 (below 1), 7855 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b1_underrun-bounce-wider-market_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b1_underrun-bounce-wider-market_1d`
Measure: `measure.py`
