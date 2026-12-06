---
plan: 103-02.b1.d1_two-day-scaled-fall-rebound_1d
idea: 103-02.b1.d1_two-day-scaled-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (962 of 962; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on the forecast (regime bars, forecast > 0, pooled): 0.000640548; OLS t, day-clustered: 1.73857 (threshold: confirm: slope > 0 with t >= 2 and top-quintile check passing; reject: slope < 0 with t <= -2)
- Supporting check: mean excess next-day return in the top quintile of positive forecasts, > 0 with t >= 1: 0.00864358, passed: True
- Counts: positive-forecast bars: 953, distinct days: 650, top-quintile bars: 191
- Decided by: The slope's |t| is below 2 (inconclusive rule).
- Reading: Situation = raw 2-day scaled return below 0 (recomputed from closes inside the window where the raw value is not recorded) with forecast > 0; the slope's t is OLS with standard errors clustered by UTC day (CR1), the top quintile is forecast >= the 80th percentile of the measured positive forecasts in the regime, its t is the ordinary t of the mean (the workflow default, the plan not naming one), and the plan's minimum counts are read on the regime's positive-forecast bars with a next-day return.
- Size: unusual move +0.66 % (t 1.83, the cases of one day together: 280 days) per case over 1 bars, 0.139 of the coin's usual move (4.73 %); normal drift in its direction +0.18 %, total +0.84 %; 375 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.739 (not below 1), 191 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/103-02.b1.d1_two-day-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/103-02.b1.d1_two-day-scaled-fall-rebound_1d`
Measure: `measure.py`
