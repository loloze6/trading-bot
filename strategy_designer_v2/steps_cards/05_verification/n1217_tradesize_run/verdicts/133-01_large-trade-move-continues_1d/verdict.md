---
plan: 133-01_large-trade-move-continues_1d
idea: 133-01_large-trade-move-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean directional 5-bar return minus normal drift per bet case: -0.0109662; t of the mean, cases of one day summed: -1.27338 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of directional unusual 5-bar return on |forecast| at signal bar: 0.0163989, passed: True
- Counts: distinct days carrying cases: 280, cases: 305
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -1.273 (below 1), 280 cases (30 needed).
- Reading: A case is the first bet (forecast rise of >= 2 points on its side from its low since the last bet) in each 5-bar cell counted from each window's first row, the drift is the coin's mean non-overlapping 5-bar return over all its windows, and the t uses day-summed deviations with a G/(G-1) correction.
- Size: unusual move -1.10 % (t -1.28, the cases of one day together: 280 days) per case over 5 bars, -0.071 of the coin's usual move (12.51 %); normal drift in its direction -0.05 %, total -1.15 %; 305 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.273 (below 1), 280 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-01_large-trade-move-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-01_large-trade-move-continues_1d`
Measure: `measure.py`
