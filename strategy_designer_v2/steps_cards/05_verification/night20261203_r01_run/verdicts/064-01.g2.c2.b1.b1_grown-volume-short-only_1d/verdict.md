---
plan: 064-01.g2.c2.b1.b1_grown-volume-short-only_1d
idea: 064-01.g2.c2.b1.b1_grown-volume-short-only
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1480 of 1480; 90 % needed).
Evidence:
- Main measure: mean of -forecast/10 x drift-adjusted 20-bar return, grid cases with forecast < 0: -0.0541317; t of the mean, cases of one day summed: -1.0309 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: drift-adjusted 20-bar return, |forecast| above median minus at/below median: 0.0259567, passed: False
- Counts: cases: 66, distinct days: 37
- Decided by: The main measure's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -1.031 (below 1), 66 cases (30 needed).
- Reading: Cases are grid bars (0, 20, 40, ... of each window) with forecast < 0 and a close 20 bars later in the same window; the drift is the coin's mean 20-bar return on that grid over all its windows; the t uses deviations summed per UTC day; the supporting check splits cases at the median |forecast| (above vs at-or-below); the plan's minimum of 30 cases on 30 distinct days is applied as 'not observable' per the workflow.
- Size: unusual move -0.43 % (t -0.11, the cases of one day together: 74 days) per case over 20 bars, -0.070 of the coin's usual move (23.73 %); normal drift in its direction -3.70 %, total -4.14 %; 81 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.031 (below 1), 66 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b1.b1_grown-volume-short-only_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2.b1.b1_grown-volume-short-only_1d`
Measure: `measure.py`
