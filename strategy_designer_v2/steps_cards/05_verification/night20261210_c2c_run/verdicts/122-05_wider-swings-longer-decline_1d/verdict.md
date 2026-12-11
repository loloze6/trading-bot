---
plan: 122-05_wider-swings-longer-decline_1d
idea: 122-05_wider-swings-longer-decline
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2578 of 2578; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-bar excess return (vs holding) on |forecast|: -0.00333691; OLS slope t: -1.38791 (threshold: confirm: slope < 0 with t <= -2 and weighted mean excess < 0; reject: slope > 0 with t >= +2; else inconclusive; fewer than 30 grid cases in regime: not enough)
- Supporting check: |forecast|-weighted mean excess 7-bar return below 0: 0.00584365, passed: False
- Counts: independent grid cases in the regime: 365
- Decided by: The slope's |t| is below 2: inconclusive.
- Reading: Cases are the bars at positions 0, 7, 14, ... of each window with a non-zero forecast, the regime columns showing falling agitated and a 7-bar forward return inside the window; holding is the coin's mean 7-bar return on the same grid over all its windows; the slope's t is the OLS t (slope / its standard error); the plan's minimum of 30 cases is applied as 'not observable'.
- Size: unusual move -0.54 % (t -0.48, the cases of one day together: 109 days) per case over 7 bars, -0.037 of the coin's usual move (13.90 %); normal drift in its direction -0.81 %, total -1.36 %; 151 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.388 (not below 1), 365 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/122-05_wider-swings-longer-decline_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/122-05_wider-swings-longer-decline_1d`
Measure: `measure.py`
