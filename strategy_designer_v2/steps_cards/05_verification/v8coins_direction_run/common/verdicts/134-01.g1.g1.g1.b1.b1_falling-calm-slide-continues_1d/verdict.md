---
plan: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d
idea: 134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (210 of 210; 90 % needed).
Evidence:
- Main measure: mean short-side drift-adjusted 10-bar return per case: 0.0493946; t of the mean, cases of one day together: 3.44494 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: deeper-half minus shallower-half mean (split at median |forecast|): 0.015142, passed: True
- Counts: cases: 170, days: 71
- Decided by: The main mean is above 0 with t >= 2 over at least 30 cases and the deeper half beats the shallower half.
- Reading: The situation is rebuilt from closes inside each window as the 1-bar return of bar t-2 over the 20-bar standard deviation (ddof 1) of daily returns ending at t-2, at or below -2, with the short side expected, and active bars too early in a window to compute it are left out of the agreement; cases are bars with forecast < 0, one per non-overlapping 10-bar grid cell of each window (the first such bar in the cell), the drift is the mean of each coin's non-overlapping 10-bar returns over all its windows, the t clusters cases by UTC day, and the halves split at the median of |forecast| as above the median versus at or below it (above-or-equal versus below if a half is empty).
- Size: unusual move +4.99 % (t 3.40, the cases of one day together: 64 days) per case over 10 bars, 0.328 of the coin's usual move (16.68 %); normal drift in its direction -0.72 %, total +4.27 %; 152 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.g1.g1.b1.b1_falling-calm-slide-continues_1d`
Measure: `measure.py`
