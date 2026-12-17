---
plan: 133-03.g1.g4.g1_deep-night-fall-day-rebound_1h
idea: 133-03.g1.g4.g1_deep-night-fall-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of excess 24-bar return on forecast (one case per coin-day): 0.000232655; OLS slope t, clustered by day: 1.55443 (threshold: confirm: slope t >= 2 (clustered by day) and mean excess > 0; reject: slope t <= -2 or mean excess t (by day) <= -2)
- Supporting check: mean excess 24-bar return over all cases > 0 (t by day = 2.859): 0.00280865, passed: True
- Counts: distinct days with cases: 3154, cases (coin-days): 17386
- Decided by: Neither the confirm nor the reject rule is met (slope t between -2 and 2, mean t above -2).
- Reading: Bar close = timestamp + 1h and the day is the UTC date of that close; the fall is the sign of the raw component (4-bar return from closes where unrecorded); per coin-day the situation bar with the larger positive forecast is kept (earlier bar on ties) and dropped if its 24-bar return leaves the window; drift is the coin's mean 24-bar return on the non-overlapping grid of all its windows; OLS with intercept and CR1 cluster-robust t by day for both the slope and the mean.
- Size: unusual move +0.09 % (t 0.90, the cases of one day together: 2971 days) per case over 24 bars, 0.020 of the coin's usual move (5.45 %); normal drift in its direction +0.17 %, total +0.26 %; 15107 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.554 (not below 1), 3154 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.g1.g4.g1_deep-night-fall-day-rebound_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g4.g1_deep-night-fall-day-rebound_1h`
Measure: `measure.py`
