---
plan: 103-02.g1.d2_calm-chop-wide-down-day-lift_1d
idea: 103-02.g1.d2_calm-chop-wide-down-day-lift
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (663 of 663; 90 % needed).
Evidence:
- Main measure: mean excess 3-day return after a forecast rise of at least 2: 0.00545979; t of the mean, cases of one day pooled: 0.98814 (threshold: positive with t >= 2 to confirm; negative with t <= -2 to reject)
- Supporting check: slope of excess 3-day return on forecast: 0.000437442, passed: True
- Counts: cases: 439, distinct days: 275
- Decided by: Inconclusive rule: the t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.988 (below 1), 439 cases (30 needed).
- Reading: The situation is a close below the previous close with the component's raw width excess (range over its 20-bar mean including the bar, minus 1, recomputed from prices where not recorded) at least 0, long side; active bars whose previous close is not in the window are left out of the agreement; a case is a forecast rise of at least 2 from its lowest positive level since the last bet (from 0 after a flat), the first per 3-bar grid cell of each window; the t pools cases per UTC day (day-clustered standard error with D/(D-1) correction); the slope is an ordinary least-squares slope of excess return on the forecast at the signal bar.
- Size: unusual move +0.55 % (t 0.99, the cases of one day together: 275 days) per case over 3 bars, 0.062 of the coin's usual move (8.36 %); normal drift in its direction +0.30 %, total +0.85 %; 439 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.988 (below 1), 439 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d2_calm-chop-wide-down-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d2_calm-chop-wide-down-day-lift_1d`
Measure: `measure.py`
