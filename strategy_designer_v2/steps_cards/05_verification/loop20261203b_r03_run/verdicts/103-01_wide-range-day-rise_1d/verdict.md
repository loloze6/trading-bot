---
plan: 103-01_wide-range-day-rise_1d
idea: 103-01_wide-range-day-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return on post_pipeline_value, regime bars, 5-bar grid: 0.00182262; slope t, cases summed per day: 1.28902 (threshold: confirm: t >= 2 with down-close slope > 0; reject: t <= -2)
- Supporting check: same slope on down-close grid cases, must be > 0: -0.00081518, passed: False
- Counts: grid cases in the regime: 559, down-close grid cases in the regime: 253, days of the regime cases: 213, days of the down-close cases: 126
- Decided by: The main slope's t lies between -2 and 2.
- Reading: Situation = any bar with a positive range multiple (graded, long side), raw value from last_history_value or recomputed as (high-low)/20-bar mean (bar t included); regime = regime_trend 'rising' and regime_agitation 'agitated'; grid = rows 0,5,10,... of each window; coin mean = mean of its grid 5-bar returns over all windows; forecast = recorded post_pipeline_value (rows without it left out); day pooling = slope t with errors summed per UTC day (cluster by day); down-close = close below the prior bar's close in the same window; the plan's minimum counts not reached give 'not observable'.
- Size: unusual move -1.10 % (t -1.36, the cases of one day together: 325 days) per case over 5 bars, -0.095 of the coin's usual move (11.22 %); normal drift in its direction +0.54 %, total -0.56 %; 527 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.289 (not below 1), 126 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-01_wide-range-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-01_wide-range-day-rise_1d`
Measure: `measure.py`
