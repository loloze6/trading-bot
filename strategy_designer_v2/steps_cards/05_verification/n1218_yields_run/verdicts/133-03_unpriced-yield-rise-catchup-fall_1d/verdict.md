---
plan: 133-03_unpriced-yield-rise-catchup-fall_1d
idea: 133-03_unpriced-yield-rise-catchup-fall
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 20-bar move in the short direction per case: None (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 cases and 10 distinct case days)
- Supporting check: none
- Counts: cases: 0, distinct case days: 0
- Decided by: Minimum counts not reached: 0 cases (30 needed) on 0 distinct days (10 needed).
- Reading: Situation rebuilt from the 2y yield's 20-bar change (pooled by date over the record) standardised by its mean absolute value over the prior 365 bars (min 91, x10 >= 20; where not computable, the detector's regime 'unknown' with a positive recorded yield change) and the coin's recorded 20-bar return >= 0, side short; cases are the first short bet (forecast fall of >= 2 points from its lowest short level since the last bet, reset at flat) in each 20-bar grid cell from each window's first row, drift is the coin's mean non-overlapping 20-bar return over all its windows, t is clustered by UTC day of the signal, and the plan's too-few-cases rule is reported as 'not observable'.
- Size: no case to measure
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-03_unpriced-yield-rise-catchup-fall_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-03_unpriced-yield-rise-catchup-fall_1d`
Measure: `measure.py`
