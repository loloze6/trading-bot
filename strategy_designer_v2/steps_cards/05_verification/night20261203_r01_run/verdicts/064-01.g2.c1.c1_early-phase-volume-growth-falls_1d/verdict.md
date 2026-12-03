---
plan: 064-01.g2.c1.c1_early-phase-volume-growth-falls_1d
idea: 064-01.g2.c1.c1_early-phase-volume-growth-falls
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1714 of 1714; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (10-bar return minus coin's mean 10-bar return): -0.00232088; t of the mean, cases of one day summed: -0.117148 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: none
- Counts: cases: 173, distinct days: 87
- Decided by: Inconclusive rule met: t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.117 (below 1), 173 cases (30 needed).
- Reading: The situation is the rising-agitated state (read from regime_trend/regime_agitation) on its first 42 bars counted inside each window (a run already present at a window's first row counts as early while its counted length is at most 42), the expected side is opposite to the sign of the raw volume log ratio (recomputed from volume where not recorded); the coin's mean 10-bar return is over the same non-overlapping grid of all its windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; the plan's minimum counts (30 cases, 20 days) give 'not observable' when not reached.
- Size: unusual move -0.70 % (t -0.58, the cases of one day together: 124 days) per case over 10 bars, -0.048 of the coin's usual move (14.71 %); normal drift in its direction +0.31 %, total -0.39 %; 142 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.117 (below 1), 173 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1_early-phase-volume-growth-falls_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c1_early-phase-volume-growth-falls_1d`
Measure: `measure.py`
