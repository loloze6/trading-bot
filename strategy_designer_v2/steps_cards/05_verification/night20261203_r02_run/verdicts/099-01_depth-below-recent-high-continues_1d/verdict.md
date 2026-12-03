---
plan: 099-01_depth-below-recent-high-continues_1d
idea: 099-01_depth-below-recent-high-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2181 of 2181; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast (in-regime, 5-bar grid): -2.88609e-05; OLS slope t, day-clustered: -0.0406557 (threshold: confirm: slope > 0 with t >= 2 (and supporting difference < 0); reject: slope < 0 with t <= -2)
- Supporting check: deepest minus shallowest third mean excess 5-bar return (Welch difference): 0.000283121, passed: False
- Counts: grid cases in the regime: 494, coins: 12, days: 248
- Decided by: The slope's |t| is below 2 (or cannot be computed): inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -0.041 (below 1), 494 cases (30 needed).
- Reading: Situation = raw depth below 0 on short bars; cases are bars at positions 0,5,10,... of each window with regime_trend 'choppy' and regime_agitation 'calm' and a non-missing forecast (zeros included); excess = 5-bar return minus the coin's mean non-overlapping 5-bar return over all its windows; slope t uses day-clustered OLS standard errors (with the usual G/(G-1)(N-1)/(N-2) correction); thirds are the floor(n/3) lowest and highest forecasts; the plan's minimum counts give 'not observable'.
- Size: unusual move -0.03 % (t -0.04, the cases of one day together: 256 days) per case over 5 bars, 0.001 of the coin's usual move (11.05 %); normal drift in its direction -0.33 %, total -0.36 %; 377 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.041 (below 1), 494 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/099-01_depth-below-recent-high-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/099-01_depth-below-recent-high-continues_1d`
Measure: `measure.py`
