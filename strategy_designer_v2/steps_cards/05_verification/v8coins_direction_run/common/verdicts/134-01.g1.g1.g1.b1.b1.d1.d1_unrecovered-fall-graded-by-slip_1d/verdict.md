---
plan: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d
idea: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (210 of 210; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar short return vs the coin's normal drift, before costs: 0.0499486; t of the mean, cases clustered by day: 3.37049 (threshold: confirm: mean > 0 with t >= 2 and rank correlation > 0; reject: t <= -2)
- Supporting check: Spearman rank correlation of |forecast| at signal with excess short return: 0.074161, passed: True
- Counts: cases: 152, days: 64
- Decided by: The mean excess short return is above 0 with t >= 2 and the rank correlation is positive.
- Reading: Situation recomputed from closes within each window (fall-day return over std of 20 daily returns, any of incl./excl. the fall day and ddof 0/1, at most -2, and close below the close two bars before, short side), active bars too early in a window to recompute left out; a case is the first short bet (forecast rise of at least 2 points on the short side) in each 10-bar grid cell from each window's first row, drift is the coin's mean 10-bar return on that grid over all its windows, t is clustered by day, and fewer than 30 cases is not observable.
- Size: unusual move +4.99 % (t 3.40, the cases of one day together: 64 days) per case over 10 bars, 0.328 of the coin's usual move (16.68 %); normal drift in its direction -0.72 %, total +4.27 %; 152 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d`
Measure: `measure.py`
