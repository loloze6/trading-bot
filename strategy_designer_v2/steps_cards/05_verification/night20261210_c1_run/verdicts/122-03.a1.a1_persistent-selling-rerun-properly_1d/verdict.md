---
plan: 122-03.a1.a1_persistent-selling-rerun-properly_1d
idea: 122-03.a1.a1_persistent-selling-rerun-properly
fit: adapted
status: mismatch
---
Situation check: 0 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): no active bar; the plan's regime is falling.
- Decided by: Only 0.0% of the bars with a non-zero forecast are bars where more than half of the last 20 days closed down with a short forecast, below the 90% required.
- Reading: Situation is the recorded raw value (up-close share minus 0.5) below 0 with a short forecast, recomputed from closes where missing; cases are grid bars (positions 0,10,20,... per window) with forecast < 0 and a full 10-bar return inside the window; the coin's mean 10-bar return is taken over all its grid bars in all windows; t clusters cases by calendar day (weighted deviations summed per day); the median split puts abs(forecast) above the median in the upper half and the rest in the lower half, with unweighted half means; fewer than 30 case-days is reported as not observable.
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-03.a1.a1_persistent-selling-rerun-properly_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-03.a1.a1_persistent-selling-rerun-properly_1d`
Measure: `measure.py`
