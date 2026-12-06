---
plan: 109-01_chop-closing-range-position-rises_1d
idea: 109-01_chop-closing-range-position-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (760 of 760; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return (minus coin's mean 5-bar return) on range_pos forecast, choppy agitated grid: 0.000782164; slope t, cases of one day summed: 0.739762 (threshold: confirm: slope t >= 2 and supporting check passes; reject: slope t <= -2)
- Supporting check: mean excess 5-bar return of top third of positive forecasts > 0: 0.00848867, passed: True
- Counts: regime grid cases: 384, distinct days: 240, cases at a positive forecast: 145
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.740 (below 1), 145 cases (30 needed).
- Reading: Forecast is range_pos post_pipeline_value (recomputed from closes inside the window where not recorded); holding is each coin's mean 5-bar return on the non-overlapping grid of all its windows; the slope's t is OLS with deviations summed per UTC day (cluster-robust, G/(G-1) correction); the top third of positive forecasts is the ceil(n/3) highest positive grid forecasts; the plan's minimum counts not reached give 'not observable'.
- Size: unusual move +1.98 % (t 1.86, the cases of one day together: 132 days) per case over 5 bars, 0.161 of the coin's usual move (11.22 %); normal drift in its direction +1.03 %, total +3.01 %; 150 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.740 (below 1), 145 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/109-01_chop-closing-range-position-rises_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/109-01_chop-closing-range-position-rises_1d`
Measure: `measure.py`
