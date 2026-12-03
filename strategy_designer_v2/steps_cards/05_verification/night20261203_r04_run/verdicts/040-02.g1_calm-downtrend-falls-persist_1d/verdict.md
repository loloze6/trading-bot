---
plan: 040-02.g1_calm-downtrend-falls-persist_1d
idea: 040-02.g1_calm-downtrend-falls-persist
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3103 of 3103; 90 % needed).
Evidence:
- Main measure: mean excess short return over 3 bars (net of coin drift), forecast < 0, non-overlapping grid: 0.000546823; t of the mean, cases summed per day: 0.145042 (threshold: confirm: mean > 0 with t >= 2 (day-clustered); reject: t <= -2)
- Supporting check: larger-half minus smaller-half mean excess short return, split at median |forecast|: 0.0054471, passed: True
- Counts: independent case-days: 371, cases: 987
- Decided by: Inconclusive: the main t is between -2 and 2 (or undefined) and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.145 (below 1), 371 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window, with t+3 inside the window) where forecast < 0; the drift is the coin's mean 3-bar return on that grid over all its windows; t clusters deviations by UTC day; the larger half is |forecast| strictly above the median, the smaller half at or below it; the plan's 30 case-day minimum, if not reached, gives 'not observable'.
- Size: unusual move +0.18 % (t 0.52, the cases of one day together: 507 days) per case over 3 bars, 0.023 of the coin's usual move (8.36 %); normal drift in its direction -0.21 %, total -0.03 %; 1062 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.145 (below 1), 371 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/040-02.g1_calm-downtrend-falls-persist_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-02.g1_calm-downtrend-falls-persist_1d`
Measure: `measure.py`
