---
plan: 096-01_wide-low-close-day-continues-down_1d
idea: 096-01_wide-low-close-day-continues-down
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1421 of 1421; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move of the cases, short direction: 0.00176736; t of the mean, cases pooled by day: 0.328608 (threshold: confirm: mean > 0 and t >= 2 with supporting difference > 0; reject: t <= -2)
- Supporting check: mean unusual move, top half minus bottom half of |forecast|: 0.0141113, passed: True
- Counts: cases: 494, distinct days: 325
- Decided by: Inconclusive: t lies between -2 and 2 (neither confirm nor reject rule met). No effect (common/verdicts.md): t in the idea's direction +0.329 (below 1), 494 cases (30 needed).
- Reading: Cases are the first forecast fall of >= 2 points (from the lowest short level since the last bet, reset at flat) in each 5-bar grid cell of a window with a full 5-bar return; the day-pooled t uses a cluster-robust standard error with G/(G-1) correction; top/bottom halves are the upper and lower n//2 cases ranked by |forecast| (the middle case dropped when n is odd); bars whose prior close lies outside the window are left out of the situation check.
- Size: unusual move +0.18 % (t 0.33, the cases of one day together: 325 days) per case over 5 bars, 0.038 of the coin's usual move (11.09 %); normal drift in its direction -0.73 %, total -0.56 %; 494 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.329 (below 1), 494 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/096-01_wide-low-close-day-continues-down_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-01_wide-low-close-day-continues-down_1d`
Measure: `measure.py`
