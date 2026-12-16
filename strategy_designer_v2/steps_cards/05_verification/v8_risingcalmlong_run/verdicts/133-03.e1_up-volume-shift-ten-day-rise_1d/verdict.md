---
plan: 133-03.e1_up-volume-shift-ten-day-rise_1d
idea: 133-03.e1_up-volume-shift-ten-day-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1464 of 1464; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast, in-regime grid bars: 0.0031062; OLS slope t, day-clustered SE (132 days): 1.278 (threshold: confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2)
- Supporting check: forecast-weighted mean excess 10-bar return, forecast > 0: 0.0431921, passed: True
- Counts: in-regime grid bars: 301, in-regime grid bars with forecast > 0: 126
- Decided by: The slope's t is between -2 and 2 (or cannot be computed).
- Reading: Holding is each coin's mean 10-bar return on the non-overlapping grid of all its windows, the regression has an intercept and a day-clustered (CR1) standard error, and the plan's minimum counts are applied as 'not observable' per the workflow.
- Size: unusual move +3.20 % (t 2.01, the cases of one day together: 179 days) per case over 10 bars, 0.186 of the coin's usual move (17.10 %); normal drift in its direction +1.82 %, total +5.02 %; 230 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.278 (not below 1), 126 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e1_up-volume-shift-ten-day-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e1_up-volume-shift-ten-day-rise_1d`
Measure: `measure.py`
