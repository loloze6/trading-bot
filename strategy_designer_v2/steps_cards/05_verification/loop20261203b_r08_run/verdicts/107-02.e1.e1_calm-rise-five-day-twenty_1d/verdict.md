---
plan: 107-02.e1.e1_calm-rise-five-day-twenty_1d
idea: 107-02.e1.e1_calm-rise-five-day-twenty
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1369 of 1369; 90 % needed).
Evidence:
- Main measure: OLS slope of 20-bar excess return on forecast, rising-calm grid bars: -3.163e-05; day-clustered t of slope: -0.00603661 (threshold: confirm: slope > 0 with t >= 2.0; reject: slope < 0 with t <= -2.0 (day-clustered t), on >= 30 cases over >= 20 distinct days)
- Supporting check: none
- Counts: grid cases: 124, distinct days: 58
- Decided by: The slope's t = -0.01 lies between -2.0 and 2.0 (the inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.006 (below 1), 124 cases (30 needed).
- Reading: Grid = rows 0, 20, 40, ... of each window with t+20 inside the window; the coin's mean 20-bar return is the mean over that grid in all its windows and all regimes; the slope is OLS with intercept, t from day-clustered (CR1) errors; minimum counts not reached give 'not observable' per the workflow.
- Size: unusual move -3.46 % (t -1.57, the cases of one day together: 111 days) per case over 20 bars, -0.162 of the coin's usual move (22.76 %); normal drift in its direction +2.93 %, total -0.53 %; 140 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.006 (below 1), 124 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.e1.e1_calm-rise-five-day-twenty_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.e1.e1_calm-rise-five-day-twenty_1d`
Measure: `measure.py`
