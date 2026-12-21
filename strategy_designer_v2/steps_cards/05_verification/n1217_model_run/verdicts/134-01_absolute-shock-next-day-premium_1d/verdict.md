---
plan: 134-01_absolute-shock-next-day-premium_1d
idea: 134-01_absolute-shock-next-day-premium
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast (day-clustered): 0.000388397; slope t, coin-days of one calendar day summed as one case: 2.70734 (threshold: confirm: slope positive with t >= 2 and the up-day check passes; reject: t <= -2, or a confirming slope with top-20% up days' mean negative with t <= -2)
- Supporting check: mean next-day excess return after top-20% up days (t of the mean): 0.00154947, passed: True
- Counts: independent days: 3864, top-20% up-day cases: 6052, top-20% down-day cases: 5995, coin-days in the regression: 30667
- Decided by: Confirm: the slope is positive with t >= 2 and the top-20% up days do not give back with t <= -2.
- Reading: The slope's t uses OLS with intercept on all coin-days and a cluster-robust error with the scores of each calendar day summed; top 20% is forecast at or above each coin's 80th percentile, an up day is a bar whose shock_up raw value exceeds shock_down's (prices where missing), the up-day t is the ordinary t of the mean, and the plan's own reject rule is applied to a confirming slope whose up days give back.
- Size: unusual move +0.00 % (t 0.01, the cases of one day together: 2879 days) per case over 1 bars, -0.001 of the coin's usual move (5.47 %); normal drift in its direction +0.17 %, total +0.17 %; 9631 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0001696 on the check half (2022 onward) against +0.0003884 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-01_absolute-shock-next-day-premium_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-01_absolute-shock-next-day-premium_1d`
Measure: `measure.py`
