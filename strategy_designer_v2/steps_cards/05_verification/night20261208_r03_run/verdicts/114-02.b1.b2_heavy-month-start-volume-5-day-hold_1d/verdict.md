---
plan: 114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d
idea: 114-02.b1.b2_heavy-month-start-volume-5-day-hold
fit: exact
status: mismatch
---
Situation check: 80 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Fewer than 90 percent of the bars with a non-zero forecast are first-of-month bars with a same-weekday volume ratio at or above 1 and a long forecast.
- Reading: Cases are bars stamped day 1 (UTC) with forecast > 0 and 5 bars left in the window; the coin's mean 5-bar return is taken on the non-overlapping grid of all its windows; the slope's t uses OLS with date-clustered standard errors (small-sample factor G/(G-1)*(N-1)/(N-2)); the plan's minimum counts not reached give 'not observable'.
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b1.b2_heavy-month-start-volume-5-day-hold_1d`
Measure: `measure.py`
