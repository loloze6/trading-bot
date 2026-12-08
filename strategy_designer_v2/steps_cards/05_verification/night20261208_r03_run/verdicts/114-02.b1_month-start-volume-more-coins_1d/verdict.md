---
plan: 114-02.b1_month-start-volume-more-coins_1d
idea: 114-02.b1_month-start-volume-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 2-day return on forecast, first-of-month cases: 0.00226807; day-clustered t of the slope: 1.52002 (threshold: confirm: slope > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 2-day return, top third minus bottom third of forecast: 0.0168333, passed: True
- Counts: distinct first-of-month dates: 124, coin-cases: 924
- Decided by: The slope's day-clustered t lies between -2 and +2.
- Reading: Cases are all first-of-month bars (UTC timestamp day 1) with a 2-bar forward return inside their window, including forecast-0 cases; holding is each coin's mean non-overlapping 2-bar return over all its windows; the clustered t uses the CR1 sandwich with clusters by calendar date; thirds are the n//3 lowest and n//3 highest cases sorted by forecast (ties by date then coin); the plan's 'fewer cases' rule is reported as 'not observable'; the situation check takes the expected side as the sign of the rebuilt (wkday_vol post-pipeline + offset)/2 on first-of-month bars, near-zero values counted as agreeing.
- Size: unusual move +0.37 % (t 0.74, the cases of one day together: 116 days) per case over 2 bars, 0.028 of the coin's usual move (7.46 %); normal drift in its direction -0.07 %, total +0.30 %; 559 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.520 (not below 1), 924 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.b1_month-start-volume-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.b1_month-start-volume-more-coins_1d`
Measure: `measure.py`
