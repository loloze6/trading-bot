---
plan: 107-01.e2_unusual-up-close-share_1d
idea: 107-01.e2_unusual-up-close-share
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast, rising calm grid cases, date-pooled: 0.00327131; OLS slope t (date-pooled): 1.52483 (threshold: t >= 2 confirms (with supporting check), t <= -2 rejects, over >= 40 cases on >= 30 distinct dates)
- Supporting check: mean excess 10-bar return of cases with forecast > 0: 0.0199942, passed: True
- Counts: cases: 299, distinct dates: 133
- Decided by: The slope's t lies between -2 and 2.
- Reading: Cases on the same date are pooled by averaging their excess returns and forecasts into one observation before the OLS regression, the holding drift is the mean of the coin's 10-bar returns on the non-overlapping grid of all its windows, the situation is a raw 20-minus-60-day share above 0 (recomputed from closes when not recorded), and a case's date is its bar's UTC day.
- Size: unusual move -0.13 % (t -0.09, the cases of one day together: 163 days) per case over 10 bars, -0.005 of the coin's usual move (16.91 %); normal drift in its direction +1.71 %, total +1.58 %; 206 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.525 (not below 1), 299 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01.e2_unusual-up-close-share_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01.e2_unusual-up-close-share_1d`
Measure: `measure.py`
