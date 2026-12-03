---
plan: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks_1d
idea: 064-01.g2.c1.c2.c2_volume-surge-fades-weeks
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (20-bar return - coin mean 20-bar return) on non-overlapping grid cases: 0.0348758; t of the mean, cases of one day summed: 0.873456 (threshold: confirm t >= 2 with Spearman > 0; reject t <= -2; at least 30 distinct days)
- Supporting check: Spearman(forecast, excess 20-bar return) > 0: 0.0861405, passed: True
- Counts: cases: 180, independent cases (distinct days) in regime: 73
- Decided by: t is strictly between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.873 (below 1), 73 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 20, 40, ... of each window, with a full 20-bar return inside the window) where forecast != 0; the coin's mean 20-bar return is taken over all grid bars of all its windows; the minimum of 30 counts distinct days of cases whose regime columns read rising and agitated; t uses deviations summed per day.
- Size: unusual move +0.31 % (t 0.12, the cases of one day together: 147 days) per case over 20 bars, -0.012 of the coin's usual move (23.73 %); normal drift in its direction +0.56 %, total +0.87 %; 183 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.873 (below 1), 73 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2.c2_volume-surge-fades-weeks_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c2.c2_volume-surge-fades-weeks_1d`
Measure: `measure.py`
