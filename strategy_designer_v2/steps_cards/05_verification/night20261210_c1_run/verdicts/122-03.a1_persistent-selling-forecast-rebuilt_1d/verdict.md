---
plan: 122-03.a1_persistent-selling-forecast-rebuilt_1d
idea: 122-03.a1_persistent-selling-forecast-rebuilt
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): no active bar; the plan's regime is falling.
Evidence:
- Main measure: slope t of 10-bar excess return regressed on forecast (falling regime, forecast < 0, day-clustered): None (threshold: confirm if t >= +2 with mean short excess > 0; reject if t <= -2; else inconclusive; minimum 100 cases on 60 distinct days)
- Supporting check: mean excess return in the short direction: None, passed: None
- Counts: cases: 0, distinct days: 0
- Decided by: The plan's minimum is not reached: 0 cases (minimum 100) on 0 distinct days (minimum 60).
- Reading: The situation is the raw up-close share minus 0.5 below 0 (down days the majority) with a short forecast, recomputed from closes where the raw value is not recorded, the regime being left to code; 'cases on the same day summed together' is read as a regression t with residual-score contributions summed per UTC day (day-clustered standard error); the coin's mean 10-bar return is taken over every grid bar of all its windows; 'fewer than 100 cases on fewer than 60 distinct days' is read as two minimum counts, either one unmet giving not observable.
- Size: no case to measure
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-03.a1_persistent-selling-forecast-rebuilt_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-03.a1_persistent-selling-forecast-rebuilt_1d`
Measure: `measure.py`
