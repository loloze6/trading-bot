---
plan: 107-03.e1.e2_smooth-rise-ten-day-continuation_1d
idea: 107-03.e1.e2_smooth-rise-ten-day-continuation
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: slope of 10-day excess return on forecast, rising-calm regime cases: 0.00395371; slope t (day-clustered): 2.1291 (threshold: slope t >= 2 confirms (with top third's mean excess > 0); t <= -2 rejects)
- Supporting check: top third of positive forecasts: mean 10-day excess return over holding: 0.0720288, passed: True
- Counts: regime cases: 299, regime cases with a positive forecast: 185, distinct days of the positive-forecast cases: 97, distinct days of the regime cases: 133
- Decided by: The slope's t is 2 or more and the top third's mean excess return is above 0.
- Reading: Cases are grid bars (0,10,20,...) in rising-calm regime including zero forecasts; the coin's mean 10-day return is taken over all its non-overlapping grid returns; the slope's t uses a day-clustered standard error (cases of one day summed); the top third is the ceil(n/3) largest positive forecasts; the 30 distinct days are counted on the positive-forecast cases; missing minimum counts give 'not observable'.
- Size: unusual move +0.99 % (t 0.65, the cases of one day together: 190 days) per case over 10 bars, 0.057 of the coin's usual move (16.91 %); normal drift in its direction +1.72 %, total +2.70 %; 250 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (34 cases, 34 days)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1.e2_smooth-rise-ten-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e1.e2_smooth-rise-ten-day-continuation_1d`
Measure: `measure.py`
