---
plan: 114-03.g1.g1_choppy-slide-twenty-day-continuation_1d
idea: 114-03.g1.g1_choppy-slide-twenty-day-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3558 of 3558; 90 % needed).
Evidence:
- Main measure: mean of position held x (10-bar forward return minus coin's mean 10-bar return), short grid cases: 0.00911239; t of the mean, cases of one day summed: 1.59776 (threshold: confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: correlation of forecast with 10-bar forward excess return: -0.0723317, passed: False
- Counts: independent grid cases (distinct days) in a position: 162, grid cases: 357
- Decided by: The t lies between -2 and 2 (or is undefined), which the plan calls inconclusive.
- Reading: Position held is postRebalance_current_allocation on grid bars with forecast < 0; the coin's mean 10-bar return is the mean of its non-overlapping grid returns over all its windows; the t clusters cases by UTC day (deviations summed per day); fewer than 30 distinct days is reported as 'not observable' per the minimum-count rule.
- Size: unusual move +0.30 % (t 0.32, the cases of one day together: 311 days) per case over 10 bars, 0.014 of the coin's usual move (16.53 %); normal drift in its direction -1.53 %, total -1.23 %; 449 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.598 (not below 1), 162 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g1.g1_choppy-slide-twenty-day-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.g1_choppy-slide-twenty-day-continuation_1d`
Measure: `measure.py`
