---
plan: 063-01.d2.e1_calm-rise-strong-week-continues_1d
idea: 063-01.d2.e1_calm-rise-strong-week-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x excess 10-bar return on grid cases: 0.010871; t of the mean, cases of one day summed: 0.836493 (threshold: confirm: mean > 0 with t >= 2 and tercile check passing; reject: mean < 0 with t <= -2)
- Supporting check: top minus bottom forecast tercile mean excess 10-bar return: 0.00151553, passed: True
- Counts: grid cases: 287, distinct days: 132
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.836 (below 1), 287 cases (30 needed).
- Reading: The situation is read as the scaled 5-day move on either side (long after a rise, short after a fall, per the Outcome's 'same direction'), from last_history_value or, where missing, the sign of the 5-day return. Grid cases are bars at positions 0, 10, 20, ... of each window with a full 10-bar return, a non-zero forecast and regime_trend 'rising' with regime_agitation 'calm'; the coin's mean 10-bar return is over the full non-overlapping grid of all its windows; the t is the mean over its standard error with case deviations summed per UTC day; terciles split the cases sorted by forecast into three near-equal groups; the plan's minimum counts (50 cases, 30 days) give 'not observable' when unmet.
- Size: unusual move -0.55 % (t -0.57, the cases of one day together: 237 days) per case over 10 bars, -0.051 of the coin's usual move (14.09 %); normal drift in its direction +0.02 %, total -0.53 %; 331 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.836 (below 1), 287 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1_calm-rise-strong-week-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1_calm-rise-strong-week-continues_1d`
Measure: `measure.py`
