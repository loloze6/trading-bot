---
plan: 036-02.g1_agitated-fall-next-day-rebound_1d
idea: 036-02.g1_agitated-fall-next-day-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (post_pipeline_value), in regime, forecast > 0: -5.88781e-05; slope t, clustered by day: -0.224674 (threshold: confirm: slope t >= 2 and forecast-weighted mean excess > 0; reject: slope t <= -2; at least 30 distinct days of forecast > 0 in the regime)
- Supporting check: forecast-weighted mean next-day excess return > 0: 0.00247606, passed: True
- Counts: distinct days of forecast > 0 in the regime: 634, days with a measured case: 627, cases (coin-bars): 1379
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.225 (below 1), 627 cases (30 needed).
- Reading: Situation checked as a down day (raw scaled_fall > 0, from the day's close-to-close fall when the raw value is not recorded) with a long forecast, regime left to code; the slope's t uses OLS of excess next-day return on post_pipeline_value with standard errors clustered by UTC day (score contributions summed per day, G/(G-1) correction); the coin's mean is over all its within-window next-day returns; the 30-day minimum counts distinct UTC days with forecast > 0 in the falling agitated regime and, being a minimum count, yields 'not observable'.
- Size: unusual move +0.27 % (t 0.97, the cases of one day together: 459 days) per case over 1 bars, 0.049 of the coin's usual move (5.08 %); normal drift in its direction +0.08 %, total +0.35 %; 933 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.225 (below 1), 627 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-02.g1_agitated-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-02.g1_agitated-fall-next-day-rebound_1d`
Measure: `measure.py`
