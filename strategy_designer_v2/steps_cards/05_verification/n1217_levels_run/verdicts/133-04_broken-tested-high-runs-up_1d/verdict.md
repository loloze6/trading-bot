---
plan: 133-04_broken-tested-high-runs-up_1d
idea: 133-04_broken-tested-high-runs-up
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 5-bar return of the cases over the coin's mean 5-bar return: 0.00456134; t of the mean, cases of a day summed: 0.7799 (threshold: confirm: mean > 0 with t >= 2 and touch-count slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of excess 5-bar return on touch count: -1.96662e-06, passed: False
- Counts: cases: 578, distinct days: 463
- Decided by: The t of the mean excess 5-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.780 (below 1), 578 cases (30 needed).
- Reading: Regime touches recomputed from highs (swing = highest of 5 bars, within the 90 bars before, 2 % band around the nearest swing high below the close) where 90 prior bars are in the window, else read from the recorded regime; the break is the recorded raw break value > 0; a case's touch count is the raw value divided by the close's margin over the crossed swing-high level when that gives an integer, else the recomputed cluster count; the t clusters cases by UTC day (deviations summed per day, with D/(D-1) correction).
- Size: unusual move +0.46 % (t 0.78, the cases of one day together: 463 days) per case over 5 bars, 0.040 of the coin's usual move (11.99 %); normal drift in its direction +0.64 %, total +1.10 %; 578 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.780 (below 1), 578 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-04_broken-tested-high-runs-up_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-04_broken-tested-high-runs-up_1d`
Measure: `measure.py`
