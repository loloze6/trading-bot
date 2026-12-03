---
plan: 061-01.g1.d1.d2_calm-big-rise-near-highs_1d
idea: 061-01.g1.d1.d2_calm-big-rise-near-highs
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1034 of 1034; 90 % needed).
Evidence:
- Main measure: date-clustered slope of 5-bar excess forward return on forecast (forecast > 0 grid bars, pooled): 0.00145691; slope t, errors clustered by date: 1.36548 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean 5-bar excess return on those grid bars: -0.00520157, passed: False
- Counts: grid bars with forecast > 0: 190, distinct dates: 128
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation = bars with a positive 1-day return (raw rise_vol_units > 0, price return where not recorded) with a positive forecast; grid = positions 0,5,10,... of each window with a full 5-bar forward return; the coin's mean 5-bar return = mean over all its grid bars in all windows; OLS with intercept and date-clustered errors (CR1 small-sample factor); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow rule.
- Size: unusual move +0.44 % (t 0.86, the cases of one day together: 285 days) per case over 5 bars, 0.042 of the coin's usual move (10.60 %); normal drift in its direction +0.63 %, total +1.07 %; 370 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.365 (not below 1), 128 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2_calm-big-rise-near-highs_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/backtests/061-01.g1.d1.d2_calm-big-rise-near-highs_1d`
Measure: `measure.py`
