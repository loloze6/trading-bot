---
plan: 104-01_up-day-no-dip-rise_1d
idea: 104-01_up-day-no-dip-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (958 of 958; 90 % needed).
Evidence:
- Main measure: Excess 3-day return, top third minus bottom third of forecast among cases: -0.00181853; Welch t: -0.237832 (threshold: Welch t >= 2 confirms (with supporting check); Welch t <= -2 rejects; at least 30 cases in each third)
- Supporting check: Forecast-weighted mean excess 3-day return of cases above 0: -0.00020446, passed: False
- Counts: cases: 561, cases in top third: 187, cases in bottom third: 187
- Decided by: Welch t of top minus bottom third lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.238 (below 1), 187 cases (30 needed).
- Reading: Cases are pooled over all coins and windows, each case taken as the first bet bar (forecast rise of at least 2 from its lowest long level since the last bet, reset at 0) in each 3-bar grid cell from the window's first row, and the thirds are the n//3 lowest and n//3 highest forecasts after a stable sort, ties split by coin and time order; fewer than 30 cases in a third is reported as not observable.
- Size: unusual move +0.03 % (t 0.07, the cases of one day together: 398 days) per case over 3 bars, -0.003 of the coin's usual move (8.52 %); normal drift in its direction +0.55 %, total +0.58 %; 561 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.238 (below 1), 187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/104-01_up-day-no-dip-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/104-01_up-day-no-dip-rise_1d`
Measure: `measure.py`
