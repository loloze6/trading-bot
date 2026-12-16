---
plan: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d
idea: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1982 of 1982; 90 % needed).
Evidence:
- Main measure: Regression slope of 5-bar forward return minus coin's normal drift on the forecast, rising-calm bars, non-overlapping 5-bar grid, coins pooled, t clustered by day: 0.000927156; slope t, deviations summed per day: 1.00232 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: none
- Counts: grid cases with a forecast above 0 in the regime: 385, distinct days: 208, rising-calm grid cases in the regression: 616
- Decided by: Inconclusive: the slope's t lies between -2 and 2.
- Reading: The regression uses every rising-calm grid bar (forecast 0 included) with the drift as each coin's mean 5-bar grid return over all its windows, the distinct days are counted on the cases with a forecast above 0, the plan's minimum counts are applied as 'not observable', and the day-clustered t uses the CR1 small-sample correction.
- Size: unusual move +0.97 % (t 1.12, the cases of one day together: 247 days) per case over 5 bars, 0.079 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +1.90 %; 342 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.002 (not below 1), 385 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day_1d`
Measure: `measure.py`
