---
plan: 061-01.g1.d1.d2.d2_calm-large-breakout-continues_1d
idea: 061-01.g1.d1.d2.d2_calm-large-breakout-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (634 of 634; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-day excess return on case forecast: 0.00103142; day-clustered t of the slope: 0.801493 (threshold: slope > 0 with t >= 2 (and supporting difference > 0) to confirm; slope < 0 with t <= -2 to reject)
- Supporting check: cases minus far-below (>=5% under 20-day high) rises, mean 5-day excess return: 0.0174133, passed: True
- Counts: cases: 306, distinct days: 215, far-below rises: 371
- Decided by: The slope's |t| is below 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.801 (below 1), 306 cases (30 needed).
- Reading: Situation = close equal to the highest close of the last 20 bars of its window (today included) with a positive one-day rise (recorded rise_sd > 0, else close above previous close) and a positive forecast; active bars without 20 bars of window history are left out of the check; a case is the first bet (forecast rise of >= 2 points from its lowest long level since the last bet, from 0 after flat) in each 5-bar grid cell from each window's first row, regressed with an intercept and day-clustered t; the supporting rises are bars in choppy calm with a positive return, close <= 95% of the 20-bar closing high and price-recomputed rise/30-day-std within the cases' min-max of the same recomputed value, read once per 5-bar grid cell; minimum counts not reached give 'not observable'.
- Size: unusual move +1.13 % (t 1.27, the cases of one day together: 215 days) per case over 5 bars, 0.098 of the coin's usual move (11.28 %); normal drift in its direction +0.51 %, total +1.65 %; 306 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.801 (below 1), 306 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2.d2_calm-large-breakout-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.g1.d1.d2.d2_calm-large-breakout-continues_1d`
Measure: `measure.py`
