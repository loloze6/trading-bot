---
plan: 135-01.d1_largest-heavy-falls-rebound_1h
idea: 135-01.d1_largest-heavy-falls-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 48-bar unusual move per case (return minus coin's normal 48-bar drift): 0.00178309; t of the mean, same-day cases pooled: 0.904128 (threshold: mean unusual move > 0 with t >= 2 (and top fifth exceeds the rest) confirms; mean < 0 with t <= -2 rejects; at least 100 cases over at least 50 distinct days)
- Supporting check: mean unusual move, top fifth of forecast size minus the other cases: 0.00387587, passed: True
- Counts: cases: 7047, distinct days: 1974, top-fifth cases: 1410
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.904 (below 1), 1410 cases (30 needed).
- Reading: A case is the workflow's bet (a rise of the long forecast of at least 2 points from its lowest level since the last bet), the first one in each 48-bar grid cell counted from each window's first row, kept only when its 48-bar return stays inside the window; the drift is the coin's mean 48-bar return on that grid over all its windows; the t pools deviations per UTC day of the signal bar (clustered standard error with G/(G-1) correction); the top fifth is the cases whose forecast is at or above the 80th percentile of case forecasts; the minimum counts make the status 'not observable' when not reached.
- Size: unusual move +0.18 % (t 0.90, the cases of one day together: 1974 days) per case over 48 bars, 0.022 of the coin's usual move (8.19 %); normal drift in its direction +0.31 %, total +0.49 %; 7047 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.904 (below 1), 1410 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/135-01.d1_largest-heavy-falls-rebound_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d1_largest-heavy-falls-rebound_1h`
Measure: `measure.py`
