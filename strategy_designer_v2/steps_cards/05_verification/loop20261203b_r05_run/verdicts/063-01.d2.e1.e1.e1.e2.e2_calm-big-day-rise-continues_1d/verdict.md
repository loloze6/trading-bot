---
plan: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues_1d
idea: 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on the case's forecast: 0.00322926; slope t, cases of a day summed (day-clustered): 1.84082 (threshold: slope t >= 2 (with mean unusual move > 0) confirms; slope t <= -2 or mean unusual move t <= -2 rejects)
- Supporting check: mean unusual move (excess 10-bar return) above 0: 0.00486629, passed: True
- Counts: cases: 326, cases on distinct days: 220
- Decided by: Inconclusive: the slope's t is between -2 and 2.
- Reading: The situation is a raw scaled_rise value above 0 (the day's return from closes where the value is not recorded) on the long side; cases are bets (a rise of at least 2 points from the lowest long forecast since the last bet, from 0 after a flat) of the forecast set to 0 outside rising-calm bars (regime_trend/regime_agitation), the first in each window's 10-bar grid cell, its forward return inside the window, the regression on the case's forecast with day-clustered standard errors (G/(G-1) correction) and the mean unusual move's t with deviations summed per day; fewer than 30 distinct days is 'not observable'. Mean unusual move t (days summed) = 0.47312355332583644.
- Size: unusual move +0.49 % (t 0.47, the cases of one day together: 220 days) per case over 10 bars, 0.007 of the coin's usual move (14.09 %); normal drift in its direction +1.66 %, total +2.15 %; 326 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.841 (not below 1), 220 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues_1d`
Measure: `measure.py`
