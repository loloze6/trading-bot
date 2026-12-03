---
plan: 091-02_up-run-gain-given-back_4h
idea: 091-02_up-run-gain-given-back
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 18-bar excess return on |forecast| (short cases): -0.000296832; slope t, day-clustered: -0.69388 (threshold: confirm: slope t <= -2 with supporting check passing; reject: slope t >= +2 or mean short-direction unusual move t <= -2)
- Supporting check: mean unusual move in the short direction (-excess) > 0: 0.00280496, passed: True
- Counts: cases: 1273, distinct days: 484
- Decided by: Inconclusive: the slope's |t| < 2 (or undefined) and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.694 (below 1), 1273 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 18, 36, ... of each window) with forecast < 0; the coin's drift is the mean of all its 18-bar grid returns over all windows; t's are day-clustered (cluster-robust OLS slope, clustered mean); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' as the workflow requires; the falling profile is regime 'unknown'.
- Size: unusual move +0.33 % (t 1.16, the cases of one day together: 1031 days) per case over 18 bars, 0.032 of the coin's usual move (9.40 %); normal drift in its direction -0.74 %, total -0.41 %; 2983 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.694 (below 1), 1273 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-02_up-run-gain-given-back_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-02_up-run-gain-given-back_4h`
Measure: `measure.py`
