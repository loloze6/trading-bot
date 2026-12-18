---
plan: 133-04_unpriced-yield-fall-catchup-rise_1d
idea: 133-04_unpriced-yield-fall-catchup-rise
fit: adapted
status: mismatch
---
Situation check: 33 % of the active bars are bars of the plan's situation on its side (90 % needed).
- Decided by: Fewer than 90% of bars with a non-zero forecast are long bars where the 2-year yield's 20-day change is at or below its 10th percentile and the coin's 20-day return is <= 0
- Reading: The yield's 'own history' percentile is the expanding rank of the 20-bar change of the record's us_2y_yield (pooled across coins by timestamp, each change inside one window, whole record when under 20 past values), the coin's mean 20-bar return is taken over all its non-overlapping grid cells, day-clustered t's use a G/(G-1) correction, and the plan's 'fewer cases is inconclusive' is reported as not observable per the workflow.
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-04_unpriced-yield-fall-catchup-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-04_unpriced-yield-fall-catchup-rise_1d`
Measure: `measure.py`
