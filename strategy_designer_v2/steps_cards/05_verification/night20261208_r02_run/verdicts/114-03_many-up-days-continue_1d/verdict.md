---
plan: 114-03_many-up-days-continue_1d
idea: 114-03_many-up-days-continue
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 14-bar excess return on forecast (in-regime, grid, pooled): -0.00122174; OLS slope t: -0.512703 (threshold: slope > 0 with t >= 2 (and top third above bottom third) confirms; slope < 0 with t <= -2 rejects)
- Supporting check: mean excess return, top third minus bottom third of forecasts: -0.00724698, passed: False
- Counts: in-regime grid cases: 1041, top third cases: 347, bottom third cases: 347
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.513 (below 1), 347 cases (30 needed).
- Reading: Situation = recomputed 28-bar close-to-close return > 0 within the window with the up_share raw value recorded, side long (forecast > 0); active bars in a window's first 28 bars, where the return cannot be computed from recorded closes, are left out of the agreement; holding = the coin's mean 14-bar return on the non-overlapping grid (positions 0, 14, 28, ... of each window) over all its windows; the slope's t is the ordinary OLS t; top and bottom thirds are the n//3 highest and n//3 lowest forecasts after a stable sort; fewer than 200 in-regime grid cases gives 'not observable'.
- Size: unusual move +0.43 % (t 0.43, the cases of one day together: 612 days) per case over 14 bars, 0.007 of the coin's usual move (20.26 %); normal drift in its direction +2.45 %, total +2.88 %; 1028 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.513 (below 1), 347 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-03_many-up-days-continue_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-03_many-up-days-continue_1d`
Measure: `measure.py`
