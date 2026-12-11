---
plan: 096-02.c2.g3_calm-uptrend-swing-expansion-decline_1d
idea: 096-02.c2.g3_calm-uptrend-swing-expansion-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1796 of 1796; 90 % needed).
Evidence:
- Main measure: t of the slope of 15-day excess return on the forecast's size (-forecast), rising calm 15-bar grid: -0.001442; OLS slope t: -0.756863 (threshold: confirm: slope negative with t <= -2 and supporting check passes; reject: slope positive with t >= +2)
- Supporting check: mean 15-day excess return on grid bars with forecast <= -2 is below 0: -0.00402039, passed: True
- Counts: rising calm grid bars: 257, grid cases with forecast <= -2: 109
- Decided by: The slope's t lies between -2 and +2: inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.757 (below 1), 109 cases (30 needed).
- Reading: Pooled OLS over all coins of the rising calm grid bars (grid at positions 0, 15, 30... of each window, forward return inside the window), with each coin's mean 15-day return taken over its full grid of all windows; the plan's minimum counts are read as 'not observable' when unmet; the situation check uses the recorded raw value (recomputed from in-window prices where not recorded) > 0 with a negative forecast.
- Size: unusual move -1.41 % (t -0.80, the cases of one day together: 138 days) per case over 15 bars, -0.049 of the coin's usual move (22.23 %); normal drift in its direction -2.73 %, total -4.14 %; 170 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.757 (below 1), 109 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/096-02.c2.g3_calm-uptrend-swing-expansion-decline_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/096-02.c2.g3_calm-uptrend-swing-expansion-decline_1d`
Measure: `measure.py`
