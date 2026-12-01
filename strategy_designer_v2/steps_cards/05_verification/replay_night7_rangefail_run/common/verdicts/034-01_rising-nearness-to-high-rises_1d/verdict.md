---
plan: 034-01_rising-nearness-to-high-rises_1d
idea: 034-01_rising-nearness-to-high-rises
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (15222 of 15222; 90 % needed).
Evidence:
- Main measure: clustered OLS slope of drift-removed 5-day return on forecast: 0.00243245; slope t (day-clustered): 2.57438 (threshold: slope t >= 2 (with positive supporting difference) confirms; t <= -2 rejects)
- Supporting check: mean drift-removed 5-day return, forecast > 0 minus forecast < 0: 0.0152355, passed: True
- Counts: independent in-profile grid cases: 2968, distinct days: 597
- Decided by: The slope's t is 2 or more and the supporting difference is positive.
- Reading: Situation side: long when the close is nearer its 20-day high than usual ((standardised distance + 10)/2 > 0), short when further, read from post_pipeline_value or rebuilt from last_history_value; in-profile grid cases are grid bars with regime_trend == 'rising' and a non-missing forecast (zeros included); drift is the mean 5-day return over all grid bars of all the coin's windows; t uses day-clustered standard errors; the plan's minimum counts are applied as 'not observable'.
- Size: unusual move +1.29 % (t 2.96, the cases of one day together: 1111 days) per case over 5 bars, 0.111 of the coin's usual move (11.93 %); normal drift in its direction +0.16 %, total +1.45 %; 2090 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/034-01_rising-nearness-to-high-rises_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/034-01_rising-nearness-to-high-rises_1d`
Measure: `measure.py`
