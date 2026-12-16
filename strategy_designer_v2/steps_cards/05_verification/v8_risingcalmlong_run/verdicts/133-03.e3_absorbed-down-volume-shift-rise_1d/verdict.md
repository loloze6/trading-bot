---
plan: 133-03.e3_absorbed-down-volume-shift-rise_1d
idea: 133-03.e3_absorbed-down-volume-shift-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1740 of 1740; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar forward excess return over holding on the forecast, in-regime grid bars: -0.000789531; OLS slope t, day-clustered: -0.929515 (threshold: confirm if day-clustered t >= 2 and supporting check passes; reject if t <= -2)
- Supporting check: mean 5-bar excess return over holding, grid bars with forecast > 0: 0.00475307, passed: True
- Counts: non-overlapping in-regime grid cases: 616, in-regime grid cases with forecast > 0: 347, days of the cases: 271
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.930 (below 1), 271 cases (30 needed).
- Reading: Situation = raw up-day volume share change < 0 with forecast > 0 on active bars; grid = rows 0,5,10,... of each window with a 5-bar forward return inside the window; holding = coin's mean non-overlapping 5-bar return over all its windows; slope from OLS with intercept, t from day-clustered (sum of x-deviation*residual per UTC day) standard error with G/(G-1) correction; supporting check on in-regime grid bars with forecast > 0; plan's minimum counts unmet -> not observable.
- Size: unusual move +0.12 % (t 0.18, the cases of one day together: 277 days) per case over 5 bars, 0.010 of the coin's usual move (11.88 %); normal drift in its direction +0.92 %, total +1.05 %; 392 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.930 (below 1), 271 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e3_absorbed-down-volume-shift-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e3_absorbed-down-volume-shift-rise_1d`
Measure: `measure.py`
