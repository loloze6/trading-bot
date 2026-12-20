---
plan: 140-01.b1.d3_rising-market-heavy-up-momentum_4h
idea: 140-01.b1.d3_rising-market-heavy-up-momentum
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (3988 of 3988; 90 % needed).
Evidence:
- Main measure: mean unusual 6-bar move per case (return minus coin's normal 6-bar drift): 0.00641991; t of the mean, cases summed per day: 2.6283 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and slope t >= 1); reject: t <= -2 or slope t <= -2)
- Supporting check: OLS slope of unusual move on signal forecast (t): 2.67087, passed: True
- Counts: cases: 2521, distinct days: 1188
- Decided by: confirm rule: the mean unusual move is above 0 with t >= 2 and the slope on the forecast is positive with t >= 1
- Reading: the situation is recomputed per window as close > prior close and volume >= 2x the mean of the 30 prior bars' volume, bars without 30 prior bars in the window are left out of the agreement, and the rising regime is not part of this check; a case is the first bet (forecast rise >= 2 from its low since the last bet, from 0 after a flat) in each 6-bar grid cell of its window, the day t uses the clustered variance sum over days of the summed deviations squared over n^2 with a D/(D-1) correction, and the slope t is the ordinary least-squares t
- Size: unusual move +0.64 % (t 2.63, the cases of one day together: 1188 days) per case over 6 bars, 0.085 of the coin's usual move (5.34 %); normal drift in its direction +0.18 %, total +0.83 %; 2521 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01.b1.d3_rising-market-heavy-up-momentum_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/common/backtests/140-01.b1.d3_rising-market-heavy-up-momentum_4h`
Measure: `measure.py`
