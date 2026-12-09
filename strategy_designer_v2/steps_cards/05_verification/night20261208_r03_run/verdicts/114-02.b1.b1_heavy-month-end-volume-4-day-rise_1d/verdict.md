---
plan: 114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d
idea: 114-02.b1.b1_heavy-month-end-volume-4-day-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope t of excess 4-bar return on forecast, month-end cases, clustered by day: 0.00179075; slope t (day-clustered): 1.20481 (threshold: confirm: slope t >= 2 and forecast-weighted mean excess > 0; reject: slope t <= -2)
- Supporting check: forecast-weighted mean excess 4-bar return: 0.00564207, passed: True
- Counts: distinct month-end days: 93, coin-cases: 693
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = bars whose UTC date is the last day of its calendar month (next day is the 1st), expected side long; a bar agrees if forecast > 0 there and the raw volume ratio, where recorded, is positive. Cases are month-end bars with forecast > 0 and t+4 inside the window; the coin's mean 4-bar return uses grid positions 0,4,8,... of each window pooled over all its windows; the slope is from OLS with an intercept and cluster-robust (CR1) standard errors by calendar day.
- Size: unusual move +0.01 % (t 0.01, the cases of one day together: 93 days) per case over 4 bars, 0.008 of the coin's usual move (10.56 %); normal drift in its direction +0.49 %, total +0.50 %; 656 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.205 (not below 1), 693 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b1.b1_heavy-month-end-volume-4-day-rise_1d`
Measure: `measure.py`
