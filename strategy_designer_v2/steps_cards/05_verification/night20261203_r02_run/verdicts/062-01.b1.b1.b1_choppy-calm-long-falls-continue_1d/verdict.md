---
plan: 062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d
idea: 062-01.b1.b1.b1_choppy-calm-long-falls-continue
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1127 of 1127; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean 10-day excess short return: 0.0301809; day-clustered t of the weighted mean: 1.51271 (threshold: confirm: |forecast|-weighted mean excess short return t >= 2 with slope on |forecast| > 0; reject: t <= -2; at least 30 cases on at least 20 distinct days)
- Supporting check: OLS slope of excess short return on |forecast| > 0: 0.000968862, passed: True
- Counts: cases: 112, distinct days: 66
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are all grid bars (positions 0, 10, 20, ... of each window, with a 10-bar forward close in the same window) with forecast < 0, with no extra regime filter since the forecast already holds it; the coin's mean 10-day return is taken on the same grid over all its windows; the t is the weighted mean over a day-clustered standard error (weighted deviations summed per day, G/(G-1) correction); the slope is ordinary least squares of excess short return on |forecast|; the plan's minimum counts, if not reached, give 'not observable'.
- Size: unusual move +1.84 % (t 1.73, the cases of one day together: 115 days) per case over 10 bars, 0.133 of the coin's usual move (14.55 %); normal drift in its direction -0.50 %, total +1.34 %; 150 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.513 (not below 1), 112 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d`
Measure: `measure.py`
