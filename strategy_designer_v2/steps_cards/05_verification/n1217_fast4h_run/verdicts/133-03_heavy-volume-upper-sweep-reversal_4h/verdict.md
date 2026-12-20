---
plan: 133-03_heavy-volume-upper-sweep-reversal_4h
idea: 133-03_heavy-volume-upper-sweep-reversal
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 3-bar excess fall on |forecast| (post_pipeline_value of sweep_volume): -0.000165476; day-clustered OLS slope t: -2.56564 (threshold: confirm: slope t >= 2 with mean excess fall > 0; reject: slope t <= -2; otherwise inconclusive; needs >= 300 independent cases on >= 100 distinct days)
- Supporting check: mean excess fall over all cases > 0: -0.000370765, passed: False
- Counts: independent cases: 13342, distinct days: 3177
- Decided by: The slope's t is -2 or less: heavier-volume sweeps are followed by smaller falls (reject rule). No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: Situation recomputed per window from prices (high above the prior 6-bar high, close below it), bars without 6 prior bars in their window left out of the check; a case is a bar with regime 'mean_reversion' and forecast < 0, skipped if it lies 3 bars or fewer after the previous kept case of the same coin in the same window and kept only if close[t+3] is in that window; the coin's normal drift is the mean 3-bar return on the non-overlapping grid (positions 0, 3, 6, ...) of all its windows; |forecast| is |post_pipeline_value| (|forecast| where it is missing); the slope's t uses a day-clustered (UTC date) standard error with a G/(G-1) correction; the plan's 'fewer is inconclusive' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move -0.03 % (t -0.50, the cases of one day together: 3182 days) per case over 3 bars, -0.003 of the coin's usual move (3.81 %); normal drift in its direction -0.08 %, total -0.11 %; 15102 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-03_heavy-volume-upper-sweep-reversal_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-03_heavy-volume-upper-sweep-reversal_4h`
Measure: `measure.py`
