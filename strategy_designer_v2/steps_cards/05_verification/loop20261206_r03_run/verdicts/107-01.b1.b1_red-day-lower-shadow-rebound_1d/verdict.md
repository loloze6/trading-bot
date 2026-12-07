---
plan: 107-01.b1.b1_red-day-lower-shadow-rebound_1d
idea: 107-01.b1.b1_red-day-lower-shadow-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2073 of 2073; 90 % needed).
Evidence:
- Main measure: mean 3-bar excess return of the cases over the coin's mean 3-bar return: 0.000823857; t of the mean, cases of one day summed: 0.18224 (threshold: confirm: mean > 0 with t >= 2 and forecast-weighted mean above the unweighted mean; reject: mean < 0 with t <= -2; at least 30 cases on at least 30 distinct days)
- Supporting check: forecast-weighted mean minus unweighted mean of excess returns: 0.000818895, passed: True
- Counts: cases: 1080, distinct days: 631
- Decided by: The t lies between -2 and +2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.182 (below 1), 1080 cases (30 needed).
- Reading: A case is a holding-period bet (forecast rise of at least 2 points from its lowest positive level since the last bet, from 0 after a flat), the first such bet in each 3-bar grid cell (positions 0, 3, 6, ... of each window) whose 3-bar forward return lies inside the window; the drift is the coin's mean 3-bar return on the same grid over all its windows pooled; the measure is the plain mean over cases and its t uses a standard error from the cases' deviations summed per UTC day; the weight is the signal bar's forecast; the plan's 'fewer than 30 cases or days' is treated as the minimum count (not observable).
- Size: unusual move +0.08 % (t 0.18, the cases of one day together: 631 days) per case over 3 bars, 0.015 of the coin's usual move (8.79 %); normal drift in its direction +0.39 %, total +0.47 %; 1080 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.182 (below 1), 1080 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/107-01.b1.b1_red-day-lower-shadow-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/107-01.b1.b1_red-day-lower-shadow-rebound_1d`
Measure: `measure.py`
