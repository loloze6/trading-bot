---
plan: 122-03_near-cost-basis-weekly-fall_1d
idea: 122-03_near-cost-basis-weekly-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1884 of 1884; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-bar forward return minus coin mean 7-bar return, on the forecast: -0.00100677; OLS slope t: -0.758595 (threshold: slope t >= 2 (with check and >= 30 cases) confirms; slope t <= -2 (>= 30 cases) rejects)
- Supporting check: mean unusual 7-bar move of the cases, short direction, above 0: -0.00942865, passed: False
- Counts: independent cases: 265
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.759 (below 1), 265 cases (30 needed).
- Reading: Cases are the bars at positions 0, 7, 14, ... of each window with regime_trend falling, regime_agitation agitated, a non-zero forecast and a close 7 bars later in the same window; the coin's mean 7-bar return (also its normal drift for the check) is taken on the same grid over all its windows, and the situation check reads a positive raw vwap_near value as close below the VWAP (recomputed from prices where not recorded).
- Size: unusual move -0.19 % (t -0.20, the cases of one day together: 193 days) per case over 7 bars, -0.017 of the coin's usual move (13.90 %); normal drift in its direction -0.81 %, total -1.00 %; 269 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.759 (below 1), 265 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/122-03_near-cost-basis-weekly-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/122-03_near-cost-basis-weekly-fall_1d`
Measure: `measure.py`
