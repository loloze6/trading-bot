---
plan: 133-01.c1_lag-rebounds-next-day_1d
idea: 133-01.c1_lag-rebounds-next-day
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: day-clustered OLS slope of next-day excess return (vs coin mean daily return) on forecast, forecast > 0: 0.000243199; slope t (day-clustered): 2.53257 (threshold: confirm: t >= 2 with mean excess return > 0; reject: t <= -2; at least 300 distinct days with forecast > 0)
- Supporting check: mean next-day return in excess of coin mean daily return, forecast > 0: 0.000566232, passed: True
- Counts: distinct days with forecast > 0: 3584, cases (coin-bars with forecast > 0): 16398
- Decided by: The slope's t is 2 or more and the mean excess return is above 0 (confirm rule).
- Reading: Every bar with forecast > 0 and a next close in the same window is a case (1-bar grid); the slope is pooled OLS of next-day return minus the coin's mean daily return over all its windows on the forecast, its t uses a day-clustered standard error (residual scores summed per day, G/(G-1) correction); the supporting mean is the plain mean over cases; too few days gives 'not observable'.
- Size: unusual move +0.08 % (t 0.87, the cases of one day together: 3270 days) per case over 1 bars, 0.017 of the coin's usual move (5.50 %); normal drift in its direction +0.13 %, total +0.21 %; 9809 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0001452 on the check half (2022 onward) against +0.0002432 on every window
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-01.c1_lag-rebounds-next-day_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1_lag-rebounds-next-day_1d`
Measure: `measure.py`
