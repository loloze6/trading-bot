---
plan: 107-03.e1.e3.e2_smooth-climb-ten-day_1d
idea: 107-03.e1.e3.e2_smooth-climb-ten-day
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1678 of 1678; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-day forward return on forecast, rising-calm grid bars: 0.00205794; OLS slope t, day-clustered: 1.00916 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-day return on grid bars with forecast > 0 is above 0: 0.0130713, passed: True
- Counts: grid cases with forecast above 0: 161, grid cases in rising calm regime: 259, days: 119
- Decided by: The slope's t lies between -2 and 2.
- Reading: Holding is each coin's mean 10-day return on the non-overlapping grid of all its windows; 'cases summed per day' is read as a day-clustered (CR1, G/(G-1)) standard error of the OLS slope; the plan's 30-case minimum is applied as 'not observable'.
- Size: unusual move +1.83 % (t 1.17, the cases of one day together: 160 days) per case over 10 bars, 0.118 of the coin's usual move (17.06 %); normal drift in its direction +1.41 %, total +3.24 %; 201 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.009 (not below 1), 161 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e2_smooth-climb-ten-day_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2_smooth-climb-ten-day_1d`
Measure: `measure.py`
