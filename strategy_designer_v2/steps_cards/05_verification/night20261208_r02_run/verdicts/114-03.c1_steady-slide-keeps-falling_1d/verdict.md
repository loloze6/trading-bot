---
plan: 114-03.c1_steady-slide-keeps-falling_1d
idea: 114-03.c1_steady-slide-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (4854 of 4854; 90 % needed).
Evidence:
- Main measure: slope of 14-bar drift-adjusted forward return on forecast (agitated, forecast < 0, non-overlapping grid): 0.000172627; OLS slope t, clustered by day: 0.0297733 (threshold: confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean unusual move short-side (-(14-bar return - drift)): 0.00862191, passed: True
- Counts: grid cases: 310, distinct days: 108
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.030 (below 1), 310 cases (30 needed).
- Reading: Grid = rows 0,14,28,... of each window; drift = the coin's mean 14-bar return over all its grid points in all windows; cases = grid bars with regime_agitation 'agitated' and forecast < 0; slope by OLS of (return - drift) on forecast with a t whose standard error clusters cases by UTC day (G/(G-1) correction); the plan's minimum of 100 cases on 60 days, when not met, gives 'not observable' per the workflow rule.
- Size: unusual move -0.22 % (t -0.17, the cases of one day together: 265 days) per case over 14 bars, -0.007 of the coin's usual move (19.53 %); normal drift in its direction -1.81 %, total -2.04 %; 356 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.030 (below 1), 310 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-03.c1_steady-slide-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-03.c1_steady-slide-keeps-falling_1d`
Measure: `measure.py`
