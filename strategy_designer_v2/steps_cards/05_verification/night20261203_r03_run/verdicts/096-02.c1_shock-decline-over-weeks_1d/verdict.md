---
plan: 096-02.c1_shock-decline-over-weeks_1d
idea: 096-02.c1_shock-decline-over-weeks
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (57 of 57; 90 % needed).
Evidence:
- Main measure: mean unusual 20-bar move after short cases, short direction: -0.00822702; t of the mean, cases of one day together: -0.296455 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2, or mean > 0 with supporting Welch t <= -2)
- Supporting check: unusual move, |forecast| above median minus below median: 0.0323575, passed: True
- Counts: cases: 39, distinct days: 32
- Decided by: Inconclusive: the main t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.296 (below 1), 39 cases (30 needed).
- Reading: A case is a forecast fall of at least 2 points from its least-short level since the last bet (from 0 after flat), the first such case in each 20-bar grid cell (counted from each window's first row) is kept and measured from its own close to 20 bars later within the window, drift is each coin's mean non-overlapping 20-bar return pooled over its windows, the day-clustered t uses a G/(G-1) correction, cases exactly at the median |forecast| are left out of the supporting split, and the plan's 'fewer than 30 cases or fewer than 25 days' is treated as a minimum count (not observable).
- Size: unusual move -0.82 % (t -0.30, the cases of one day together: 32 days) per case over 20 bars, -0.081 of the coin's usual move (21.32 %); normal drift in its direction -2.53 %, total -3.36 %; 39 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.296 (below 1), 39 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/096-02.c1_shock-decline-over-weeks_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-02.c1_shock-decline-over-weeks_1d`
Measure: `measure.py`
