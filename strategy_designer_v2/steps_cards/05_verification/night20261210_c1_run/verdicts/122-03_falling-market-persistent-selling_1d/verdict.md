---
plan: 122-03_falling-market-persistent-selling_1d
idea: 122-03_falling-market-persistent-selling
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): no active bar; the plan's regime is falling.
Evidence:
- Main measure: least-squares slope of 10-bar excess return on forecast (falling regime, non-overlapping grid): None (threshold: t >= 2 with supporting check passing confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean of excess return x position sign on short grid bars: None, passed: None
- Counts: distinct days with in-regime grid cases: 252, days with a nonzero forecast: 0, in-regime grid cases: 1321
- Decided by: Minimum count not reached: the plan needs at least 60 distinct days with in-regime grid cases and at least 30 of them with a nonzero forecast.
- Reading: Grid = rows 0,10,20,... of each window; in-regime = regime_trend 'falling'; the regressor is post_pipeline_value where recorded, else the bar's forecast column (0 where the component was not active); the coin's mean 10-bar return is the mean over all its windows' grid bars; the position's sign in the supporting check is the forecast's sign; the plan's 'fewer than that is inconclusive' is reported as 'not observable' per the workflow; t is clustered by day (cases of one day summed) with G/(G-1) correction.
- Size: no case to measure
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-03_falling-market-persistent-selling_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-03_falling-market-persistent-selling_1d`
Measure: `measure.py`
