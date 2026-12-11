---
plan: 033-01.d2.b2_outsized-fall-three-day-rebound_1d
idea: 033-01.d2.b2_outsized-fall-three-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: slope t of 3-bar excess forward return on forecast (grid cases, forecast > 0, day-clustered): 0.000763093; slope t (day-clustered): 1.10882 (threshold: confirm if slope t >= 2 and mean excess > 0; reject if slope t <= -2; else inconclusive)
- Supporting check: mean 3-bar forward return in excess of coin drift > 0: 0.00751712, passed: True
- Counts: grid cases with a positive forecast: 410, days with cases: 196
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0,3,6,... per window) with forecast > 0 and a 3-bar forward return inside the window, excess over the coin's mean 3-bar grid return over all its windows; 'cases of the same day summed together' is read as an OLS slope with day-clustered standard errors (residual scores summed per day, small-sample factor G/(G-1)*(n-1)/(n-2)); the plan's 'fewer than 30 cases' is applied as the minimum count (not observable); the situation is a raw scaled fall > 0 (a down day), long side.
- Size: unusual move +0.33 % (t 0.66, the cases of one day together: 375 days) per case over 3 bars, 0.038 of the coin's usual move (8.71 %); normal drift in its direction +0.23 %, total +0.56 %; 731 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.109 (not below 1), 196 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/033-01.d2.b2_outsized-fall-three-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/033-01.d2.b2_outsized-fall-three-day-rebound_1d`
Measure: `measure.py`
