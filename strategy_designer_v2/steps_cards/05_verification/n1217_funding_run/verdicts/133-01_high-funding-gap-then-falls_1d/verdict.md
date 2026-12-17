---
plan: 133-01_high-funding-gap-then-falls_1d
idea: 133-01_high-funding-gap-then-falls
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: |forecast|-weighted mean directional (short) excess 7-bar return: -0.0143892; day-clustered t of the weighted mean: -1.34877 (threshold: confirm: weighted mean > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; reject: weighted mean < 0 with t <= -2; at least 300 cases on at least 200 distinct days)
- Supporting check: top third minus bottom third (by |forecast|) mean directional excess return: -0.0313923, passed: False
- Counts: cases: 1645, distinct days: 250
- Decided by: The day-clustered t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.349 (below 1), 1645 cases (30 needed).
- Reading: Cases are the grid bars at positions 0, 7, 14, ... of each window with a forecast below 0 and a full 7-bar return inside the window; the coin's mean is taken over all its grid returns in all windows; the t uses per-day sums of weighted deviations with a G/(G-1) correction; the thirds come from sorting the cases by |forecast| (stable order) and splitting them into three near-equal groups, compared by plain means; a shortfall in the plan's minimum counts is reported as 'not observable'.
- Size: unusual move -0.50 % (t -1.10, the cases of one day together: 904 days) per case over 7 bars, -0.029 of the coin's usual move (14.33 %); normal drift in its direction -0.67 %, total -1.17 %; 2070 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.349 (below 1), 1645 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-01_high-funding-gap-then-falls_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-01_high-funding-gap-then-falls_1d`
Measure: `measure.py`
