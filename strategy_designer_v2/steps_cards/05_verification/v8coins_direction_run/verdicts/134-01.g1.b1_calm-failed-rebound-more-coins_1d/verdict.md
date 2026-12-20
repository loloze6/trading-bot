---
plan: 134-01.g1.b1_calm-failed-rebound-more-coins_1d
idea: 134-01.g1.b1_calm-failed-rebound-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean short-direction excess 10-bar return: 0.029075; t of the weighted mean, cases summed per day: 1.9704 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess fall on |forecast|: -0.000478987, passed: False
- Counts: cases: 119, days with cases: 70
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive.
- Reading: The situation is recomputed inside each window as the bar t-2 one-day return over the std of the 20 returns ending on it (simple or log, ddof 1 or 0, with a 0.05 tolerance on -2), active bars whose t-2 lacks 20 returns of history in the window are left out of the agreement, and the side checked is forecast < 0; cases are bars with forecast <= -2, taken once per 10-bar grid cell of each window (the first case in the cell, as the workflow's case definition), weighted by |forecast|, with no calm filter beyond the record's own, and the plan's 'fewer than 30 cases' is applied as the minimum count.
- Size: unusual move +3.09 % (t 2.09, the cases of one day together: 70 days) per case over 10 bars, 0.207 of the coin's usual move (16.61 %); normal drift in its direction -0.69 %, total +2.40 %; 119 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.970 (not below 1), 70 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1_calm-failed-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1_calm-failed-rebound-more-coins_1d`
Measure: `measure.py`
