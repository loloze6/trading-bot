---
plan: 058-03.g1.b1.b2_calm-downtrend-falls-continue_1d
idea: 058-03.g1.b1.b2_calm-downtrend-falls-continue
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3224 of 3224; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar excess return on forecast (cases: forecast<0, falling calm, 3-bar grid): 0.000392973; OLS slope t: 1.17612 (threshold: confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2)
- Supporting check: mean short-side excess return, -(excess), above 0: 0.00283888, passed: True
- Counts: grid cases: 1027, distinct days: 375
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: The situation is a negative raw 5-day return (fall5 last_history_value, recomputed from closes where missing) with a short forecast; cases are grid bars (positions 0,3,6,... of each window) with forecast<0 and regime_trend=='falling' and regime_agitation=='calm' and a 3-bar forward return inside the window; the coin's mean 3-bar return is taken over all grid bars of all its windows; distinct days are UTC calendar dates of the case bars; the slope t is the ordinary OLS slope t of excess on forecast; the plan's 'fewer than the minimum counts' is reported as 'not observable'.
- Size: unusual move +0.09 % (t 0.25, the cases of one day together: 498 days) per case over 3 bars, 0.013 of the coin's usual move (8.36 %); normal drift in its direction -0.18 %, total -0.09 %; 992 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.176 (not below 1), 1027 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/058-03.g1.b1.b2_calm-downtrend-falls-continue_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/058-03.g1.b1.b2_calm-downtrend-falls-continue_1d`
Measure: `measure.py`
