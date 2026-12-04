---
plan: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain_1d
idea: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (270 of 270; 90 % needed).
Evidence:
- Main measure: t of the pooled slope of excess 3-day forward return on forecast, situation grid bars: 0.000252495; t of OLS slope (pooled, n=379): 0.164609 (threshold: confirm if slope t >= 2 with positive supporting check; reject if slope t <= -2)
- Supporting check: forecast-weighted mean excess 3-day return, grid bars with forecast > 0: 0.00545631, passed: True
- Counts: situation grid bars: 379, situation grid bars with forecast > 0: 65, grid bars with forecast > 0 (supporting check): 83
- Decided by: Inconclusive rule: slope t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.165 (below 1), 65 cases (30 needed).
- Reading: The situation check and the sample use close[t]/close[t-20]-1 > 0 computed inside each window, so a window's first 20 bars (no close 20 bars back in the window) are left out; the grid is positions 0,3,6,... of each window with the 3-bar return inside the window; the coin's mean 3-day return is over all its windows' grid bars; the supporting check is read on all grid bars with forecast > 0; the plan's minimum counts (60 situation grid bars, 30 with forecast > 0) are applied as minimum counts giving 'not observable'.
- Size: unusual move -0.01 % (t -0.01, the cases of one day together: 88 days) per case over 3 bars, -0.020 of the coin's usual move (8.52 %); normal drift in its direction +0.23 %, total +0.22 %; 102 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.165 (below 1), 65 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain_1d`
Measure: `measure.py`
