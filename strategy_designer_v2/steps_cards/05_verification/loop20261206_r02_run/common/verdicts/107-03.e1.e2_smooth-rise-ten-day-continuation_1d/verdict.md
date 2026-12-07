---
plan: 107-03.e1.e2_smooth-rise-ten-day-continuation_1d
idea: 107-03.e1.e2_smooth-rise-ten-day-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3092 of 3092; 90 % needed).
Evidence:
- Main measure: slope of 10-day excess return on forecast, rising-calm regime cases: 0.00293017; slope t (day-clustered): 1.97664 (threshold: slope t >= 2 confirms (with top third's mean excess > 0); t <= -2 rejects)
- Supporting check: top third of positive forecasts: mean 10-day excess return over holding: 0.047838, passed: True
- Counts: regime cases: 482, regime cases with a positive forecast: 292, distinct days of the positive-forecast cases: 123, distinct days of the regime cases: 167
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (0,10,20,...) in rising-calm regime including zero forecasts; the coin's mean 10-day return is taken over all its non-overlapping grid returns; the slope's t uses a day-clustered standard error (cases of one day summed); the top third is the ceil(n/3) largest positive forecasts; the 30 distinct days are counted on the positive-forecast cases; missing minimum counts give 'not observable'.
- Size: unusual move +0.85 % (t 0.68, the cases of one day together: 262 days) per case over 10 bars, 0.044 of the coin's usual move (16.68 %); normal drift in its direction +1.48 %, total +2.33 %; 394 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.977 (not below 1), 123 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1.e2_smooth-rise-ten-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/107-03.e1.e2_smooth-rise-ten-day-continuation_1d`
Measure: `measure.py`
