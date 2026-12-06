---
plan: 096-02_large-fall-against-swing-continues_1d
idea: 096-02_large-fall-against-swing-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (57 of 57; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 5-bar move (return minus coin's normal 5-bar drift): -0.00503366; t of the mean, days clustered: -0.420103 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual move on forecast size: None, passed: None
- Counts: cases: 54, distinct days: 43
- Decided by: The day-clustered t is between -2 and 2 (or undefined), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.420 (below 1), 54 cases (30 needed).
- Reading: Situation bars are bars with a close in the lowest quarter of the range and a fall of at least 2 30-day standard deviations, read from the recorded shock component divided by (high-close)/(high-low) or recomputed in-window from closes with or without the current bar; a case is the first short bet (forecast magnitude rising >= 2 points from its low since the last bet) in each 5-bar grid cell of a window with a full 5-bar forward return; the slope is OLS of the unusual move on |forecast| at the signal; the t uses a day-clustered standard error; below the plan's minimum counts the status is 'not observable'.
- Size: unusual move -0.50 % (t -0.43, the cases of one day together: 43 days) per case over 5 bars, -0.053 of the coin's usual move (11.09 %); normal drift in its direction -0.70 %, total -1.21 %; 54 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.420 (below 1), 54 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/096-02_large-fall-against-swing-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-02_large-fall-against-swing-continues_1d`
Measure: `measure.py`
