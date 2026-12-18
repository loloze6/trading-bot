---
plan: 133-05_one-day-outrun-falls-back_1d
idea: 133-05_one-day-outrun-falls-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 2-bar move of short cases, short direction: 0.000895147; t of the mean, cases of one day summed: 0.717251 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual move on |forecast|: -0.000248896, passed: False
- Counts: distinct days carrying cases: 3081, cases: 7799
- Decided by: The t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.717 (below 1), 3081 cases (30 needed).
- Reading: A case is a short bet per the holding-period rule (the forecast's short magnitude rising by >= 2 points from its lowest level on the short side since its last bet, reset to 0 when flat, starting from 0 each window), taken once per non-overlapping 2-bar grid cell of each window (its first bet in the cell), with the 2-bar return from that bar's close inside the window; drift is the coin's mean 2-bar return on the grid of all its windows; the t clusters cases by UTC day; the plan's 'fewer than 100 distinct days' minimum is applied as 'not observable'.
- Size: unusual move +0.09 % (t 0.72, the cases of one day together: 3081 days) per case over 2 bars, 0.013 of the coin's usual move (7.59 %); normal drift in its direction -0.27 %, total -0.18 %; 7799 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.717 (below 1), 3081 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-05_one-day-outrun-falls-back_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-05_one-day-outrun-falls-back_1d`
Measure: `measure.py`
