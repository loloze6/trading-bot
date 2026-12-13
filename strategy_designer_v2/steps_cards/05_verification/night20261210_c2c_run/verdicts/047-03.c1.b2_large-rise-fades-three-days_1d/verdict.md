---
plan: 047-03.c1.b2_large-rise-fades-three-days_1d
idea: 047-03.c1.b2_large-rise-fades-three-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: mean unusual 3-day move after short bets (short direction, beyond holding drift): -0.533996; t of the mean, cases of one day summed: -0.644485 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2; at least 30 cases on at least 30 distinct days)
- Supporting check: slope of unusual move on |forecast| at signal: 0.0742721, passed: True
- Counts: cases: 299, distinct days: 128
- Decided by: The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.644 (below 1), 299 cases (30 needed).
- Reading: A case is a grid bar (positions 0, 3, 6, ... of each window) on which a short bet occurs (forecast deepening by >= 2 points from its shallowest short level since the last bet, from 0 after flat or a side change) with a close 3 bars later in the same window; drift is the coin's mean 3-bar return on the same grid over all its windows; t uses per-day summed deviations (day-clustered standard error); the slope regresses the unusual move on |forecast| at the signal; minimum counts unmet give 'not observable'.
- Size: unusual move -0.80 % (t -1.67, the cases of one day together: 327 days) per case over 3 bars, -0.098 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -1.15 %; 667 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.644 (below 1), 299 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/047-03.c1.b2_large-rise-fades-three-days_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/047-03.c1.b2_large-rise-fades-three-days_1d`
Measure: `measure.py`
