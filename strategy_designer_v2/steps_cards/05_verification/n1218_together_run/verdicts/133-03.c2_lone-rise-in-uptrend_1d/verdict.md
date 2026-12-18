---
plan: 133-03.c2_lone-rise-in-uptrend_1d
idea: 133-03.c2_lone-rise-in-uptrend
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (1131 of 1131; 90 % needed).
Evidence:
- Main measure: mean unusual 10-bar move after each case: 0.0103573; t of the mean, cases of one day summed: 0.675668 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days)
- Supporting check: least-squares slope of unusual move on forecast at case > 0: 0.0011123, passed: True
- Counts: cases: 437, distinct days: 310
- Decided by: Inconclusive rule: t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.676 (below 1), 437 cases (30 needed).
- Reading: Band taken as the workflow default of 2 forecast points; a case is the first bet in each 10-bar grid cell counted from each window's first row, with its 10-bar return inside the window; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; too few cases is reported as not observable.
- Size: unusual move +1.04 % (t 0.68, the cases of one day together: 310 days) per case over 10 bars, 0.035 of the coin's usual move (16.53 %); normal drift in its direction +1.40 %, total +2.44 %; 437 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.676 (below 1), 437 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-03.c2_lone-rise-in-uptrend_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03.c2_lone-rise-in-uptrend_1d`
Measure: `measure.py`
