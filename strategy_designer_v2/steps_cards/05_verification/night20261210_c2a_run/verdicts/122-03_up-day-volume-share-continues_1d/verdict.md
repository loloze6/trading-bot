---
plan: 122-03_up-day-volume-share-continues_1d
idea: 122-03_up-day-volume-share-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (10330 of 10330; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return on up_vol_share post_pipeline_value: 0.00181029; OLS slope t: 1.46967 (threshold: confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2; at least 100 grid cases)
- Supporting check: mean excess return, top third of forecasts minus bottom third: 0.0158027, passed: True
- Counts: independent grid cases: 2014
- Decided by: The slope's |t| is below 2, which the plan calls inconclusive.
- Reading: Grid = positions 0,5,10,... of each window with a full 5-bar forward return; coin mean = mean of all its grid 5-bar returns over all windows; regressor = post_pipeline_value (forecast where missing); thirds = the floor(n/3) lowest and highest forecasts after a stable sort.
- Size: unusual move +0.95 % (t 1.41, the cases of one day together: 774 days) per case over 5 bars, 0.052 of the coin's usual move (11.99 %); normal drift in its direction +0.85 %, total +1.80 %; 1238 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.470 (not below 1), 2014 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-03_up-day-volume-share-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/122-03_up-day-volume-share-continues_1d`
Measure: `measure.py`
