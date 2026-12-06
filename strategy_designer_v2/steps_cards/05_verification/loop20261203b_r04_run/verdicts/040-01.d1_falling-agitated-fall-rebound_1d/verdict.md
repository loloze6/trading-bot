---
plan: 040-01.d1_falling-agitated-fall-rebound_1d
idea: 040-01.d1_falling-agitated-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, in-regime bars (day-clustered t): 0.000155774; OLS slope t, day-clustered: 0.612428 (threshold: slope t >= 2 with positive forecast-weighted mean excess return confirms; t <= -2 rejects; otherwise inconclusive; min 50 in-regime bars with forecast > 0 over >= 30 days)
- Supporting check: forecast-weighted mean excess next-day return, in-regime bars with forecast > 0: 0.00201446, passed: True
- Counts: in-regime bars with forecast > 0: 1187, distinct days: 576, in-regime bars in the regression: 2407
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.612 (below 1), 576 cases (30 needed).
- Reading: Situation check: active bars (forecast != 0) must be down days (day_fall raw value < 0, from last_history_value, else close/prev close - 1) with a positive forecast; the regression uses every in-regime bar with a next-day return in the same window (forecast 0 included), excess = next-day return minus the coin's mean next-day return over all its windows, slope t from OLS with day-clustered standard errors (CR1 correction); the plan's minimum counts are applied as 'not observable' per the workflow rule.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 406 days) per case over 1 bars, 0.001 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.11 %; 756 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.612 (below 1), 576 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/040-01.d1_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/040-01.d1_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
