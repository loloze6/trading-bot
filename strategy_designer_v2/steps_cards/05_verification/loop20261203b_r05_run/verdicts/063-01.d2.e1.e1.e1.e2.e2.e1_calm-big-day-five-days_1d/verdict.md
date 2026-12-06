---
plan: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days_1d
idea: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move of the cases (return minus coin's mean 5-bar return): 0.00754577; t of the mean, cases of one day summed: 0.778133 (threshold: t >= 2 over at least 30 case-days to confirm (with slope > 0); t <= -2 over at least 30 case-days to reject)
- Supporting check: least-squares slope of per-case unusual 5-bar move on the forecast: 0.00160625, passed: True
- Counts: case-days: 166, cases: 301
- Decided by: The main measure's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.778 (below 1), 166 cases (30 needed).
- Reading: A case is a bar at positions 0, 5, 10, ... of each window with forecast > 0 and a close 5 bars later in the same window, the coin's drift is the mean 5-bar return on the same grid over all its windows, the t uses a standard error clustered by UTC day (case deviations summed per day), and the plan's 'fewer than 30 case-days' is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.41 % (t 0.73, the cases of one day together: 370 days) per case over 5 bars, 0.014 of the coin's usual move (10.58 %); normal drift in its direction +0.86 %, total +1.27 %; 581 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.778 (below 1), 166 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days_1d`
Measure: `measure.py`
