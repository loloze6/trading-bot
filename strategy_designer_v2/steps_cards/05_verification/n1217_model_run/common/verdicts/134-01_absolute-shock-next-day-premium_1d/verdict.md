---
plan: 134-01_absolute-shock-next-day-premium_1d
idea: 134-01_absolute-shock-next-day-premium
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast (day-clustered): 0.000365175; slope t, coin-days of one calendar day summed as one case: 2.65875 (threshold: confirm: slope positive with t >= 2 and the up-day check passes; reject: t <= -2, or a confirming slope with top-20% up days' mean negative with t <= -2)
- Supporting check: mean next-day excess return after top-20% up days (t of the mean): 0.00126355, passed: True
- Counts: independent days: 3864, top-20% up-day cases: 11099, top-20% down-day cases: 11050, coin-days in the regression: 56144
- Decided by: Confirm: the slope is positive with t >= 2 and the top-20% up days do not give back with t <= -2.
- Reading: The slope's t uses OLS with intercept on all coin-days and a cluster-robust error with the scores of each calendar day summed; top 20% is forecast at or above each coin's 80th percentile, an up day is a bar whose shock_up raw value exceeds shock_down's (prices where missing), the up-day t is the ordinary t of the mean, and the plan's own reject rule is applied to a confirming slope whose up days give back.
- Size: unusual move +0.01 % (t 0.14, the cases of one day together: 3187 days) per case over 1 bars, 0.001 of the coin's usual move (5.45 %); normal drift in its direction +0.15 %, total +0.17 %; 17557 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-01_absolute-shock-next-day-premium_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/134-01_absolute-shock-next-day-premium_1d`
Measure: `measure.py`
