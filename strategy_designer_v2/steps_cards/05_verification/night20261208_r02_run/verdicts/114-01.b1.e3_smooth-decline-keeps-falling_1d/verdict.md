---
plan: 114-01.b1.e3_smooth-decline-keeps-falling_1d
idea: 114-01.b1.e3_smooth-decline-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of 14-bar excess return on forecast (grid bars with forecast < 0): 0.000190695; OLS t of slope: 0.248028 (threshold: confirm: slope > 0 with t >= 2 on >= 100 cases; reject: slope < 0 with t <= -2 on >= 100 cases)
- Supporting check: forecast coefficient in OLS of excess return on forecast and 28-day return (t >= 2, positive): 0.119318, passed: False
- Counts: grid bars with forecast < 0: 1105, supporting regression cases: 847
- Decided by: Main t between -2 and 2 (or slope sign not matching): the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.248 (below 1), 847 cases (30 needed).
- Reading: Situation read as raw component (28-day return x efficiency ratio) < 0 with forecast < 0; coin mean 14-bar return taken over all non-overlapping grid bars of all its windows; OLS with intercept and classical standard errors; supporting regression uses the grid bars where the 28-day return is computable inside the window; fewer than 100 cases gives 'not observable' as the workflow requires.
- Size: unusual move +1.60 % (t 2.00, the cases of one day together: 627 days) per case over 14 bars, 0.063 of the coin's usual move (20.26 %); normal drift in its direction -2.36 %, total -0.75 %; 1169 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.248 (below 1), 847 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.e3_smooth-decline-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e3_smooth-decline-keeps-falling_1d`
Measure: `measure.py`
