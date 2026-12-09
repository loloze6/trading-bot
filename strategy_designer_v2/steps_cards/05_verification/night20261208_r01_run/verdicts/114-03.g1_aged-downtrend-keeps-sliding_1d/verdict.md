---
plan: 114-03.g1_aged-downtrend-keeps-sliding_1d
idea: 114-03.g1_aged-downtrend-keeps-sliding
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (9030 of 9030; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-bar return on abs(forecast), grid cases with forecast < 0: -0.00110943; t, SE clustered by day (CR0): -0.950727 (threshold: confirm: slope < 0 with t <= -2 and top-third mean excess < 0; reject: slope > 0 with t >= +2)
- Supporting check: mean excess 10-bar return of top third of cases by abs(forecast): -0.010965, passed: True
- Counts: independent grid cases: 861, windows with cases: 24, days with cases: 226
- Decided by: The slope's t lies between -2 and +2.
- Reading: Several literal choices were made: the grid is positions 0,10,... of each window with a full 10 bars ahead; holding is each coin's mean 10-bar return on that grid over all its windows; the t uses CR0 day-clustered errors without small-sample correction; the top third is the n//3 largest abs(forecast) cases; the 'windows' minimum counts distinct window labels; the plan's minimums for cases and windows are reported as 'not observable'.
- Size: unusual move -0.70 % (t -0.68, the cases of one day together: 281 days) per case over 10 bars, -0.038 of the coin's usual move (14.50 %); normal drift in its direction -0.70 %, total -1.40 %; 376 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +0.951 (below 1), 24 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g1_aged-downtrend-keeps-sliding_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1_aged-downtrend-keeps-sliding_1d`
Measure: `measure.py`
