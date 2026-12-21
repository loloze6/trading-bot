---
plan: 138-01.e1.e2_choppy-fall-times-volume-rebound_1d
idea: 138-01.e1.e2_choppy-fall-times-volume-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6281 of 6281; 90 % needed).
Evidence:
- Main measure: mean of forecast x next-day excess return, choppy bars with forecast>0: 0.0417536; t by day (cases of a day summed): 2.63116 (threshold: t >= 2 with a positive mean to confirm (and tercile difference > 0); t <= -2 with a negative mean to reject)
- Supporting check: top minus bottom tercile mean next-day excess return (Welch t 3.31): 0.00583611, passed: True
- Counts: forecast>0 cases: 6225, distinct days: 1994, top tercile cases: 2075, middle tercile cases: 2075, bottom tercile cases: 2075
- Decided by: The main measure is positive with t >= 2 and the top-minus-bottom tercile difference is above 0.
- Reading: The down day is read from the sign of the component's raw value (the close-to-close return where it is missing) with the expected side long, regime ignored in the check; cases are choppy-regime bars (regime_trend == 'choppy') with forecast > 0 and a next close in the same window, the excess return subtracts the coin's mean next-day return over all its windows, the day-clustered t sums each day's deviations, terciles are three equal-count groups ranked by forecast (ties by coin and time), and the supporting check passes when the top-minus-bottom difference is above 0 (its Welch t reported); unreached minimum counts give 'not observable'.
- Size: unusual move +0.29 % (t 1.44, the cases of one day together: 1280 days) per case over 1 bars, 0.057 of the coin's usual move (5.36 %); normal drift in its direction +0.13 %, total +0.42 %; 3400 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01.e1.e2_choppy-fall-times-volume-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/138-01.e1.e2_choppy-fall-times-volume-rebound_1d`
Measure: `measure.py`
