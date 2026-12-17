---
plan: 134-01_choppy-calm-slide-continues_1d
idea: 134-01_choppy-calm-slide-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1342 of 1342; 90 % needed).
Evidence:
- Main measure: mean unusual 10-bar move of the short cases, in the short direction: 0.0083029; t of the mean, cases of one day taken together: 0.802913 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: slope of 10-bar return minus drift on forecast (grid, regime, forecast < 0): 0.00204356, passed: True
- Counts: cases: 176, distinct days: 140, supporting check bars: 130
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.803 (below 1), 176 cases (30 needed).
- Reading: A case is the first short bet (rise of the short forecast of at least 2 points from its lowest level since the last bet, reset at flat) in each 10-bar grid cell counted from each window's first row; the day-clustered t uses the D/(D-1) small-sample factor; the supporting check keeps grid bars with regime_trend 'choppy', regime_agitation 'calm' and forecast < 0.
- Size: unusual move +0.83 % (t 0.81, the cases of one day together: 140 days) per case over 10 bars, 0.060 of the coin's usual move (16.70 %); normal drift in its direction -0.85 %, total -0.02 %; 176 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.803 (below 1), 176 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/134-01_choppy-calm-slide-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/134-01_choppy-calm-slide-continues_1d`
Measure: `measure.py`
