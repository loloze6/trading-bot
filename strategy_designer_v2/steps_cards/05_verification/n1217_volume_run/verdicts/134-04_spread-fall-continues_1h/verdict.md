---
plan: 134-04_spread-fall-continues_1h
idea: 134-04_spread-fall-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 48-bar move of short cases (short-signed, after drift): -0.00165061; t grouped by day: -0.391996 (threshold: confirm: mean > 0 with day-grouped t >= 2 and size check > 0; reject: mean < 0 with t <= -2)
- Supporting check: larger-|forecast| half minus smaller half (Welch t 0.893): 0.00697304, passed: True
- Counts: cases: 865, distinct days: 684
- Decided by: The day-grouped t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.392 (below 1), 865 cases (30 needed).
- Reading: Situation recomputed per window from closes and volumes (24-bar return < 0, top-3 hourly volumes of the last 24 bars <= 25 % of their total, side short), active bars where it cannot be computed (14) left out of the agreement; a case is the first short bet (a fall of the forecast of at least 2 points from its lowest short level since the last bet, from 0 after flat or a side change) in each 48-bar cell counted from each window's first row; drift is the coin's mean 48-bar return on that grid over all its windows; the day t sums deviations per UTC day of the signal bar; the size check splits cases sorted by |forecast| into the top and bottom n//2 (the middle case dropped when n is odd) and passes when the difference is above 0.
- Size: unusual move -0.17 % (t -0.39, the cases of one day together: 684 days) per case over 48 bars, -0.025 of the coin's usual move (8.19 %); normal drift in its direction -0.43 %, total -0.60 %; 865 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.392 (below 1), 865 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/134-04_spread-fall-continues_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-04_spread-fall-continues_1h`
Measure: `measure.py`
