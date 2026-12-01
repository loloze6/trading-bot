---
plan: 059-01.b1_calm-swing-scaled-move-continues_1d
idea: 059-01.b1_calm-swing-scaled-move-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (7984 of 7984; 90 % needed).
Evidence:
- Main measure: slope of the 5-bar forward return minus drift on the forecast: 0.000441399; slope t, day-clustered: 1.28497 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases: 1556, distinct days: 438
- Decided by: Inconclusive rule met: t 1.28 is between -2 and 2.
- Reading: The situation is a non-zero raw scaled move with the forecast on its sign; calm is not checked (the code's regime); the drift is the mean 5-bar return on all grid bars of all windows of the coin; the regression has an intercept and its t uses standard errors clustered by UTC day (CR1 correction).
- Size: unusual move +0.37 % (t 1.04, the cases of one day together: 753 days) per case over 5 bars, 0.031 of the coin's usual move (10.60 %); normal drift in its direction -0.03 %, total +0.34 %; 1274 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.285 (not below 1), 1556 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/059-01.b1_calm-swing-scaled-move-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/059-01.b1_calm-swing-scaled-move-continues_1d`
Measure: `measure.py`
