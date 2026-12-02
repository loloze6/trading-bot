---
plan: 059-01.b1_calm-swing-scaled-move-continues_1d
idea: 059-01.b1_calm-swing-scaled-move-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (17369 of 17369; 90 % needed).
Evidence:
- Main measure: slope of the 5-bar forward return minus drift on the forecast: 0.000245902; slope t, day-clustered: 0.732171 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases: 3373, distinct days: 507
- Decided by: Inconclusive rule met: t 0.73 is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.732 (below 1), 3373 cases (30 needed).
- Reading: The situation is a non-zero raw scaled move with the forecast on its sign; calm is not checked (the code's regime); the drift is the mean 5-bar return on all grid bars of all windows of the coin; the regression has an intercept and its t uses standard errors clustered by UTC day (CR1 correction).
- Size: unusual move +0.15 % (t 0.47, the cases of one day together: 1081 days) per case over 5 bars, 0.011 of the coin's usual move (11.28 %); normal drift in its direction +0.00 %, total +0.15 %; 2792 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.732 (below 1), 3373 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/059-01.b1_calm-swing-scaled-move-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/common/backtests/059-01.b1_calm-swing-scaled-move-continues_1d`
Measure: `measure.py`
