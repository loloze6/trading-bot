---
plan: 135-01_choppy-calm-swing-widening-falls_1d
idea: 135-01_choppy-calm-swing-widening-falls
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1494 of 1494; 90 % needed).
Evidence:
- Main measure: t of slope of 10-bar excess return on forecast, choppy-calm grid cases: -2.62955; OLS slope t (slope -0.00308136): -2.62955 (threshold: confirm if t >= 2 (with check passing); reject if t <= -2; otherwise inconclusive)
- Supporting check: mean 10-bar excess return on grid cases with forecast <= -2 below 0: 0.0222429, passed: False
- Counts: grid cases in the regime: 299, grid cases with forecast <= -2: 119
- Decided by: The slope's t is -2 or less: larger widening is followed by higher excess returns. No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: Grid = rows 0,10,20,... of each window with a full 10-bar return inside the window; the coin's mean 10-bar return is taken over all its grid points in all windows (any regime); the regression pools all coins with an intercept by OLS; choppy calm = regime_trend 'choppy' and regime_agitation 'calm'; below the minimum counts the status is 'not observable' as the workflow requires.
- Size: unusual move -0.04 % (t -0.03, the cases of one day together: 157 days) per case over 10 bars, -0.006 of the coin's usual move (16.70 %); normal drift in its direction -0.86 %, total -0.90 %; 198 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/135-01_choppy-calm-swing-widening-falls_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/135-01_choppy-calm-swing-widening-falls_1d`
Measure: `measure.py`
