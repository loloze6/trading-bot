---
plan: 122-03.a1.g1_calm-falling-persistent-selling_1d
idea: 122-03.a1.g1_calm-falling-persistent-selling
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): no active bar; the plan's regime is falling calm.
Evidence:
- Main measure: OLS slope of 10-bar excess return on abs(forecast), falling calm short cases: None (threshold: confirm: slope < 0 with t <= -2 and mean excess < 0, >= 30 cases; reject: slope > 0 with t >= +2)
- Supporting check: mean excess 10-bar return over cases below 0: None, passed: None
- Counts: cases: 0, days: 0
- Decided by: Fewer than 30 cases (0) on the 10-bar grid in falling calm with a short forecast.
- Reading: Cases are grid bars (positions 0,10,20,... per window) with a full 10-bar forward return inside the window, the coin's mean 10-bar return is taken on the same grid over all its windows, and 'one day at a time' is read as a day-clustered standard error of the slope.
- Size: no case to measure
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-03.a1.g1_calm-falling-persistent-selling_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-03.a1.g1_calm-falling-persistent-selling_1d`
Measure: `measure.py`
