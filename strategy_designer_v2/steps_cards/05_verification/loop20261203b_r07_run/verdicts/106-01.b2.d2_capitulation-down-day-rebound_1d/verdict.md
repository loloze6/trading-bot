---
plan: 106-01.b2.d2_capitulation-down-day-rebound_1d
idea: 106-01.b2.d2_capitulation-down-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (478 of 478; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar excess forward return on forecast, grid bars with forecast > 0: 0.00190165; slope t, day-clustered: 1.27854 (threshold: confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2; fewer than 100 cases: inconclusive (not observable))
- Supporting check: forecast-weighted mean excess 3-bar return > 0: 0.0228816, passed: True
- Counts: grid cases with forecast > 0: 141, days of cases: 106
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = 1-bar return < 0 (recorded day_fall raw value, else prices) and close[t-1] < close[t-6] inside the window, long side; active bars whose 6 prior in-window bars are missing are left out of the agreement share; the drift is the coin's mean 3-bar return over all grid bars of all its windows, and 'cases on the same day summed together' is read as a day-clustered standard error of the OLS slope (slope x residual contributions summed per UTC day, with a G/(G-1) correction).
- Size: unusual move +0.49 % (t 0.71, the cases of one day together: 213 days) per case over 3 bars, 0.060 of the coin's usual move (8.56 %); normal drift in its direction +0.53 %, total +1.03 %; 271 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.279 (not below 1), 106 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.d2_capitulation-down-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.d2_capitulation-down-day-rebound_1d`
Measure: `measure.py`
