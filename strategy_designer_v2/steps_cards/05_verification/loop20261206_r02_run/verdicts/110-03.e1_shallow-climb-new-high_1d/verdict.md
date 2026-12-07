---
plan: 110-03.e1_shallow-climb-new-high_1d
idea: 110-03.e1_shallow-climb-new-high
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (59 of 59; 90 % needed).
Evidence:
- Main measure: mean 10-bar excess return of cases over the coin's rising-calm grid mean: 0.0243915; t of the mean, cases summed per day: 0.59936 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess return on post_pipeline_value: -0.0214729, passed: False
- Counts: cases: 38, distinct days: 33
- Decided by: |t| < 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.599 (below 1), 38 cases (30 needed).
- Reading: Bets follow the holding-period rule (a rise of the positive forecast of at least 2 points from its lowest level since the last bet, from 0 after a flat), the first bet in each 10-bar grid cell of a window is the case, the benchmark is each case's own coin's mean 10-bar return over its grid bars whose regime_trend is rising and regime_agitation calm across all its windows, the t clusters cases by UTC day, and the plan's minimums of 30 cases and 30 distinct days are applied as minimum counts (not observable).
- Size: unusual move +3.93 % (t 0.98, the cases of one day together: 33 days) per case over 10 bars, 0.188 of the coin's usual move (16.91 %); normal drift in its direction +2.00 %, total +5.93 %; 38 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.599 (below 1), 38 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-03.e1_shallow-climb-new-high_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03.e1_shallow-climb-new-high_1d`
Measure: `measure.py`
