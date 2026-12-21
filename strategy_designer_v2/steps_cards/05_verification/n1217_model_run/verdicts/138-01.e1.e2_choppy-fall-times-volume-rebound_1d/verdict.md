---
plan: 138-01.e1.e2_choppy-fall-times-volume-rebound_1d
idea: 138-01.e1.e2_choppy-fall-times-volume-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: mean of forecast x next-day excess return, choppy bars with forecast>0: 0.0398707; t by day (cases of a day summed): 2.46615 (threshold: t >= 2 with a positive mean to confirm (and tercile difference > 0); t <= -2 with a negative mean to reject)
- Supporting check: top minus bottom tercile mean next-day excess return (Welch t 3.51): 0.0079468, passed: True
- Counts: forecast>0 cases: 3377, distinct days: 1681, top tercile cases: 1125, middle tercile cases: 1126, bottom tercile cases: 1126
- Decided by: The main measure is positive with t >= 2 and the top-minus-bottom tercile difference is above 0.
- Reading: The down day is read from the sign of the component's raw value (the close-to-close return where it is missing) with the expected side long, regime ignored in the check; cases are choppy-regime bars (regime_trend == 'choppy') with forecast > 0 and a next close in the same window, the excess return subtracts the coin's mean next-day return over all its windows, the day-clustered t sums each day's deviations, terciles are three equal-count groups ranked by forecast (ties by coin and time), and the supporting check passes when the top-minus-bottom difference is above 0 (its Welch t reported); unreached minimum counts give 'not observable'.
- Size: unusual move +0.19 % (t 0.90, the cases of one day together: 997 days) per case over 1 bars, 0.041 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.35 %; 1827 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.02488 on the check half (2022 onward) against +0.03987 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01.e1.e2_choppy-fall-times-volume-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01.e1.e2_choppy-fall-times-volume-rebound_1d`
Measure: `measure.py`
