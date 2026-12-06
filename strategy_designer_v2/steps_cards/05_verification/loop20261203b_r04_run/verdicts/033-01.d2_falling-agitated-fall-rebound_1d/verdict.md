---
plan: 033-01.d2_falling-agitated-fall-rebound_1d
idea: 033-01.d2_falling-agitated-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return (vs coin mean daily return) on forecast, in-regime forecast>0 bars: 0.000319758; slope t (day-clustered): 1.11768 (threshold: slope t >= 2 (with weighted mean > 0) confirms; t <= -2 rejects; at least 30 cases and 20 distinct days)
- Supporting check: forecast-weighted mean next-day excess return > 0: 0.0022097, passed: True
- Counts: in-regime fall-day cases: 1187, distinct days: 576
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = a down day (raw scaled_fall < 0, else close below previous close) held long, regime excluded from this check; in-regime means regime_trend=='falling' and regime_agitation=='agitated'; every in-regime bar with forecast>0 and a next close in its window is a case (1-bar horizon grid = every bar); the slope's t uses a day-clustered standard error (per-day sums of (x-mean x)*residual, no small-sample correction); the plan's 'fewer than 30 cases or 20 days' is treated as a minimum count giving 'not observable'.
- Size: unusual move +0.02 % (t 0.09, the cases of one day together: 419 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 781 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.118 (not below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/033-01.d2_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/033-01.d2_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
