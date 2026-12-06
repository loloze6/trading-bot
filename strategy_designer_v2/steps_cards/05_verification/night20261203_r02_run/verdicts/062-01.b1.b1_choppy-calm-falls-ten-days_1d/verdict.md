---
plan: 062-01.b1.b1_choppy-calm-falls-ten-days_1d
idea: 062-01.b1.b1_choppy-calm-falls-ten-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1197 of 1197; 90 % needed).
Evidence:
- Main measure: mean short-side 10-day excess return over holding, forecast < 0 grid bars: 0.0112485; t of the mean, same-day cases summed as one (day-clustered): 1.01193 (threshold: confirm: mean > 0 with t >= 2 (and supporting check > 0); reject: mean < 0 with t <= -2)
- Supporting check: larger-half minus smaller-half mean excess at median |forecast|: 0.011267, passed: True
- Counts: grid cases: 120, grid cases on distinct days: 78
- Decided by: The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule.
- Reading: Holding is each coin's mean 10-day return on its non-overlapping grids of all windows; the t uses the mean over cases with a standard error from per-day summed deviations; the larger half is |forecast| strictly above the median and the smaller half at or below it.
- Size: unusual move +0.68 % (t 0.69, the cases of one day together: 178 days) per case over 10 bars, 0.056 of the coin's usual move (14.55 %); normal drift in its direction -0.50 %, total +0.18 %; 223 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.012 (not below 1), 78 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/062-01.b1.b1_choppy-calm-falls-ten-days_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/062-01.b1.b1_choppy-calm-falls-ten-days_1d`
Measure: `measure.py`
