---
plan: 134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days_1d
idea: 134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: mean unusual short-side 3-bar move per case: 0.0321241; t of the mean, cases clustered by day: 3.09445 (threshold: confirm: mean > 0 with t >= 2 and check passing; reject: mean < 0 with t <= -2)
- Supporting check: above-median |forecast| cases minus below-median cases, mean unusual short move: -0.0349683, passed: False
- Counts: distinct case days: 53, cases: 91
- Decided by: t >= 2 but the supporting check fails, which the plan calls inconclusive.
- Reading: Situation recomputed from prices (1-bar return two bars ago over the 20-bar std of daily returns <= -2, close below the close two bars earlier, forecast negative), falling back to the detector's 'trending' regime and the recorded slide value where the window's prices are too short; cases are the first short bet in each 3-bar grid cell of a window; the median split excludes cases exactly at the median; t is clustered by UTC day with a G/(G-1) correction; fewer than 30 case days gives 'not observable'.
- Size: unusual move +3.21 % (t 3.12, the cases of one day together: 53 days) per case over 3 bars, 0.387 of the coin's usual move (8.83 %); normal drift in its direction -0.20 %, total +3.02 %; 91 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.094 (not below 1), 53 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d1.d1.d1_unrecovered-fall-short-three-days_1d`
Measure: `measure.py`
