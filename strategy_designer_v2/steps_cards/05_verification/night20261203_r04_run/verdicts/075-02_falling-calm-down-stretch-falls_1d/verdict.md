---
plan: 075-02_falling-calm-down-stretch-falls_1d
idea: 075-02_falling-calm-down-stretch-falls
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1517 of 1517; 90 % needed).
Evidence:
- Main measure: mean signed unusual 10-bar move of short cases (return minus normal 10-bar drift, signed short): 0.00136297; t of the mean, cases of one day summed: 0.132681 (threshold: confirm: mean > 0 with t >= 2 and deep-minus-shallow > 0; reject: mean < 0 with t <= -2; at least 30 independent cases)
- Supporting check: deep minus shallow mean signed unusual move (|forecast| vs cases' median): 0.0212233, passed: True
- Counts: independent cases: 294, days with cases: 188
- Decided by: t lies between -2 and 2 No effect (common/verdicts.md): t in the idea's direction +0.133 (below 1), 188 cases (30 needed).
- Reading: A case is the first short bet (forecast rise of at least 2 on its side) in each 10-bar grid cell of a window, the 30 independent cases are counted as these cases, the drift is the coin's mean non-overlapping 10-bar return over all its windows, and cases exactly at the median |forecast| belong to neither group.
- Size: unusual move +0.14 % (t 0.13, the cases of one day together: 188 days) per case over 10 bars, 0.020 of the coin's usual move (15.04 %); normal drift in its direction -0.48 %, total -0.34 %; 294 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.133 (below 1), 188 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/075-02_falling-calm-down-stretch-falls_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/075-02_falling-calm-down-stretch-falls_1d`
Measure: `measure.py`
