---
plan: 134-01_calm-failed-rebound-slide_1d
idea: 134-01_calm-failed-rebound-slide
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return (minus coin's normal 10-bar drift) on forecast, mean_reversion bars: 0.000601684; slope t, clustered by day: 0.505475 (threshold: confirm: slope > 0 with t >= 2 and mean excess of forecast<0 cases < 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-bar return of forecast<0 cases: -0.0262307, passed: True
- Counts: independent bars with regime mean_reversion: 239, of which forecast < 0: 123
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.505 (below 1), 123 cases (30 needed).
- Reading: Regime 'mean_reversion' is read from the record's detector column `regime` (which already carries the calm veto); independence is a greedy per-coin, per-window skip of any mean_reversion bar starting within 10 bars of the previously kept one; the normal drift is the coin's mean 10-bar return on the 0,10,20,... grid of all its windows; the slope t is cluster-robust (CR1) by UTC day; below the plan's minimum counts the status is 'not observable' as the workflow requires.
- Size: unusual move +3.09 % (t 2.09, the cases of one day together: 70 days) per case over 10 bars, 0.207 of the coin's usual move (16.61 %); normal drift in its direction -0.69 %, total +2.40 %; 119 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.505 (below 1), 123 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01_calm-failed-rebound-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01_calm-failed-rebound-slide_1d`
Measure: `measure.py`
