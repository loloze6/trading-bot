---
plan: 064-01.g2.c1_early-phase-volume-growth-fades_1d
idea: 064-01.g2.c1_early-phase-volume-growth-fades
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1064 of 1064; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (5-bar return minus the coin's mean 5-bar return), grid cases: -0.0119803; t of the mean, cases summed per day: -1.00335 (threshold: confirm: mean > 0 with t >= 2 on >= 30 days; reject: mean < 0 with t <= -2 on >= 30 days)
- Supporting check: none
- Counts: independent days with a nonzero forecast on the grid: 130, cases: 208
- Decided by: The t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -1.003 (below 1), 208 cases (30 needed).
- Reading: The situation is read as the plan's graded comparison: on bars the detector set to 'trending' (its fresh-regime rule), the forecast must be short where 30-bar volume grew against the 30 bars before (raw log ratio > 0) and long where it shrank; the case t is the t of the per-day sums of the cases' values, and fewer than 30 independent days is reported as not observable.
- Size: unusual move +0.33 % (t 0.35, the cases of one day together: 126 days) per case over 5 bars, -0.005 of the coin's usual move (11.10 %); normal drift in its direction +0.07 %, total +0.40 %; 133 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.003 (below 1), 208 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1_early-phase-volume-growth-fades_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1_early-phase-volume-growth-fades_1d`
Measure: `measure.py`
