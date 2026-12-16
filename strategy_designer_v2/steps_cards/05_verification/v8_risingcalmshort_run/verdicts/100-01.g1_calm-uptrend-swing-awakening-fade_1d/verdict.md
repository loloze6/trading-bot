---
plan: 100-01.g1_calm-uptrend-swing-awakening-fade_1d
idea: 100-01.g1_calm-uptrend-swing-awakening-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1172 of 1172; 90 % needed).
Evidence:
- Main measure: mean unusual 20-day move in the short direction (net of the coin's mean 20-day return): -0.036142; t of the mean, cases of a day together: -0.944152 (threshold: confirm: mean > 0 with day-clustered t >= 2 on >= 30 cases and slope < 0; reject: t <= -2 on >= 30 cases)
- Supporting check: slope of drift-adjusted 20-day return on |forecast|: -0.00499896, passed: True
- Counts: cases: 110, days with cases: 96
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.944 (below 1), 96 cases (30 needed).
- Reading: A case is the first bet (short forecast deepening >= 2 points below its shallowest short level since the last bet, reset to 0 when flat and at each window start) in each 20-bar grid cell counted from the window's first row, with its 20-bar forward return required to end inside the window; the drift is the coin's mean 20-bar return on the non-overlapping grid of all its windows; the t clusters cases by UTC day with a G/(G-1) correction; the slope regresses (return - drift) on |forecast| at the signal bar.
- Size: unusual move -3.61 % (t -0.95, the cases of one day together: 96 days) per case over 20 bars, -0.089 of the coin's usual move (23.02 %); normal drift in its direction -2.87 %, total -6.48 %; 110 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.944 (below 1), 96 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/100-01.g1_calm-uptrend-swing-awakening-fade_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/100-01.g1_calm-uptrend-swing-awakening-fade_1d`
Measure: `measure.py`
