---
plan: 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d
idea: 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (640 of 640; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, in rising calm: 8.4411e-05; t (day-clustered): 0.250024 (threshold: confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean next-day excess return, in-regime coin-days with forecast > 0: 0.000948394, passed: True
- Counts: in-regime coin-days with forecast > 0: 637, distinct days: 474, in-regime coin-days: 2704, in-regime days: 1236
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.250 (below 1), 474 cases (30 needed).
- Reading: The situation is the recorded raw component (20-day return over the mean absolute 20-day return of the past 365 days, minus 1) above 0 with a positive forecast, an active bar without a recorded raw value counting as not agreeing; the main measure is the OLS slope of next-day excess return on the forecast over all in-regime coin-days (forecast 0 included), its t from day-clustered standard errors (scores summed per day, CR1 correction); the minimums are 300 in-regime coin-days with forecast > 0 over 100 distinct days, and missing them gives 'not observable'.
- Size: unusual move +0.32 % (t 0.59, the cases of one day together: 166 days) per case over 1 bars, 0.062 of the coin's usual move (5.19 %); normal drift in its direction +0.15 %, total +0.46 %; 201 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.250 (below 1), 474 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day_1d`
Measure: `measure.py`
