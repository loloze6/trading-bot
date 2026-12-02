---
plan: 061-01.g1.d1.d2_calm-big-rise-near-highs_1d
idea: 061-01.g1.d1.d2_calm-big-rise-near-highs
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2193 of 2193; 90 % needed).
Evidence:
- Main measure: date-clustered slope of 5-bar excess forward return on forecast (forecast > 0 grid bars, pooled): 0.00128361; slope t, errors clustered by date: 1.47845 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean 5-bar excess return on those grid bars: -0.00468329, passed: False
- Counts: grid bars with forecast > 0: 408, distinct dates: 185
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation = bars with a positive 1-day return (raw rise_vol_units > 0, price return where not recorded) with a positive forecast; grid = positions 0,5,10,... of each window with a full 5-bar forward return; the coin's mean 5-bar return = mean over all its grid bars in all windows; OLS with intercept and date-clustered errors (CR1 small-sample factor); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow rule.
- Size: unusual move +0.48 % (t 0.89, the cases of one day together: 459 days) per case over 5 bars, 0.041 of the coin's usual move (11.28 %); normal drift in its direction +0.53 %, total +1.02 %; 812 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.478 (not below 1), 185 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d2_calm-big-rise-near-highs_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.g1.d1.d2_calm-big-rise-near-highs_1d`
Measure: `measure.py`
