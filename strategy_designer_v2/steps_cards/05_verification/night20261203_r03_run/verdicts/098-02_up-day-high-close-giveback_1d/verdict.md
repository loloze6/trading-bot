---
plan: 098-02_up-day-high-close-giveback_1d
idea: 098-02_up-day-high-close-giveback
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1540 of 1540; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted 2-bar return on abs(forecast), short cases on the 2-bar grid: -0.000392281; OLS slope t: -0.668658 (threshold: confirm: slope < 0 with t <= -2 and top-third mean < 0; reject: slope > 0 with t >= +2)
- Supporting check: mean drift-adjusted 2-bar return of top third by abs(forecast): -0.0012119, passed: True
- Counts: cases: 733, distinct days: 425
- Decided by: The slope's |t| is below 2. No effect (common/verdicts.md): t in the idea's direction +0.669 (below 1), 733 cases (30 needed).
- Reading: The first bar of each window is left out of the situation check; the top third is the ceil(n/3) cases with the largest abs(forecast) (stable sort), the drift is the coin's mean 2-bar return on the same non-overlapping grid over all its windows, distinct days are UTC calendar dates of the case bars, and the plan's minimum counts lead to 'not observable'.
- Size: unusual move +0.10 % (t 0.40, the cases of one day together: 585 days) per case over 2 bars, 0.034 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.17 %; 977 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.669 (below 1), 733 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-02_up-day-high-close-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-02_up-day-high-close-giveback_1d`
Measure: `measure.py`
