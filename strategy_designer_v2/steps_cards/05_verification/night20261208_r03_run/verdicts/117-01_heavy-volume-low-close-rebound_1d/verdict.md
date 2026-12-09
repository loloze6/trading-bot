---
plan: 117-01_heavy-volume-low-close-rebound_1d
idea: 117-01_heavy-volume-low-close-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast, pooled, day-clustered: 0.000409678; t (day-clustered SE): 2.81724 (threshold: confirm: t >= 2 with top-fifth mean excess > 0; reject: t <= -2; otherwise inconclusive)
- Supporting check: mean next-day excess return of top-fifth forecast cases: 0.00690652, passed: True
- Counts: down-day cases: 14498, top fifth cases: 2900, days of cases (clusters): 2934
- Decided by: The slope's t is 2 or more and the top-fifth mean excess return is above 0.
- Reading: Situation = close below the prior close in the same window with the raw component above 0 (close below the high, volume above 0) and a long forecast, active bars on a window's first row (no prior close) left out of the check; cases = down-day bars with forecast > 0 and a next close in the window; the top fifth = cases with forecast at or above the 80th percentile of case forecasts; slope from OLS with intercept, t with day-clustered standard errors (CR1 small-sample correction); below the plan's minimum counts the status is 'not observable'.
- Size: unusual move +0.17 % (t 1.43, the cases of one day together: 2497 days) per case over 1 bars, 0.030 of the coin's usual move (5.50 %); normal drift in its direction +0.14 %, total +0.31 %; 10015 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0003318 on the check half (2022 onward) against +0.0004097 on every window
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/117-01_heavy-volume-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/117-01_heavy-volume-low-close-rebound_1d`
Measure: `measure.py`
