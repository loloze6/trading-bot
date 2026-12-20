---
plan: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d
idea: 134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar short return vs the coin's normal drift, before costs: 0.0448148; t of the mean, cases clustered by day: 2.46103 (threshold: confirm: mean > 0 with t >= 2 and rank correlation > 0; reject: t <= -2)
- Supporting check: Spearman rank correlation of |forecast| at signal with excess short return: 0.0910593, passed: True
- Counts: cases: 85, days: 48
- Decided by: The mean excess short return is above 0 with t >= 2 and the rank correlation is positive.
- Reading: Situation recomputed from closes within each window (fall-day return over std of 20 daily returns, any of incl./excl. the fall day and ddof 0/1, at most -2, and close below the close two bars before, short side), active bars too early in a window to recompute left out; a case is the first short bet (forecast rise of at least 2 points on the short side) in each 10-bar grid cell from each window's first row, drift is the coin's mean 10-bar return on that grid over all its windows, t is clustered by day, and fewer than 30 cases is not observable.
- Size: unusual move +4.48 % (t 2.49, the cases of one day together: 48 days) per case over 10 bars, 0.300 of the coin's usual move (16.61 %); normal drift in its direction -0.57 %, total +3.91 %; 85 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (69 cases, 36 days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d1.d1_unrecovered-fall-graded-by-slip_1d`
Measure: `measure.py`
