---
plan: 133-04.g1_calm-downtrend-low-break-continues_1d
idea: 133-04.g1_calm-downtrend-low-break-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (6712 of 6712; 90 % needed).
Evidence:
- Main measure: mean signed (short) unusual 5-bar move of the cases, day-clustered t: 0.00287089; t of the mean, cases of one day summed: 0.701008 (threshold: confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2; fewer than 30 cases on distinct days: not enough)
- Supporting check: upper minus lower half (median |forecast|) mean signed unusual move: 0.00184689, passed: True
- Counts: cases: 1187, cases on distinct days: 742
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.701 (below 1), 742 cases (30 needed).
- Reading: A case is the first bar in each non-overlapping 5-bar grid cell (from each window's first row) where the forecast falls at least 2 points on the short side from its least-short level since the last bet (from 0 after flat), its return runs from that bar's close to close 5 bars later inside the window (cases without 5 bars left are dropped), holding is the coin's mean 5-bar return on the grid of all its windows, the t uses the cases' deviations summed per UTC day with a K/(K-1) correction, the count is the number of distinct days, and the supporting split puts cases with |forecast| strictly above the median in the upper half.
- Size: unusual move +0.29 % (t 0.70, the cases of one day together: 742 days) per case over 5 bars, 0.026 of the coin's usual move (11.86 %); normal drift in its direction -0.34 %, total -0.05 %; 1187 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.701 (below 1), 742 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-04.g1_calm-downtrend-low-break-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-04.g1_calm-downtrend-low-break-continues_1d`
Measure: `measure.py`
