---
plan: 133-02.g2.d1_crowd-up-burst-keeps-rising_1d
idea: 133-02.g2.d1_crowd-up-burst-keeps-rising
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 10-bar return after each case minus the coin's normal 10-bar drift: 0.0286494; t of the mean, same-day cases as one: 2.88627 (threshold: confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman(forecast, 10-bar excess return) > 0: 0.0307898, passed: True
- Counts: cases: 1086, distinct days: 704
- Decided by: The mean excess return is positive with t >= 2 and the Spearman correlation is above 0.
- Reading: rise3 is recomputed as close[t]/close[t-3]-1 inside each window and active bars whose first 3 bars lack it are left out of the agreement; a case is the first bet (long forecast rising >= 2 points from its low since the last bet) in each 10-bar grid cell of a window, its 10-bar return minus the coin's mean 10-bar grid return over all windows, with t from day-clustered errors (deviations summed per UTC day) and a missing minimum count read as not observable.
- Size: unusual move +2.86 % (t 2.89, the cases of one day together: 704 days) per case over 10 bars, 0.137 of the coin's usual move (16.98 %); normal drift in its direction +1.23 %, total +4.09 %; 1086 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.01554 on the check half (2022 onward) against +0.02865 on every window
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.d1_crowd-up-burst-keeps-rising_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.d1_crowd-up-burst-keeps-rising_1d`
Measure: `measure.py`
