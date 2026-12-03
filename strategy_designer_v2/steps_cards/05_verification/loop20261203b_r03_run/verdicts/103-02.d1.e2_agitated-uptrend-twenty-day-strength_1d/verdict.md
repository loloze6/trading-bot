---
plan: 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d
idea: 103-02.d1.e2_agitated-uptrend-twenty-day-strength
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1556 of 1556; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-bar forward return on forecast (regime grid bars, zeros included): 0.00326221; OLS slope t: 2.32441 (threshold: confirm: slope > 0 with t >= 2 (and supporting check, >= 30 forecast>0 cases); reject: slope < 0 with t <= -2 (>= 30 forecast>0 cases))
- Supporting check: mean excess 10-bar return of forecast>0 grid cases > 0: 0.00311427, passed: True
- Counts: grid cases in regime: 282, grid cases with forecast > 0: 156
- Decided by: Positive slope with t >= 2, mean excess return of forecast>0 cases above 0, and at least 30 such cases.
- Reading: Situation = raw scaled 20-day return > 0 (long side), falling back to the in-window 20-bar return sign where the raw value is unrecorded; grid = rows 0,10,20,... of each window with a full 10-bar forward return; regime = regime_trend 'rising' and regime_agitation 'agitated'; normal drift = mean of the coin's non-overlapping 10-bar grid returns over all its windows; slope t = ordinary OLS t; fewer than 30 forecast>0 cases is reported as 'not observable' per the minimum-count rule.
- Size: unusual move -0.51 % (t -0.29, the cases of one day together: 151 days) per case over 10 bars, -0.024 of the coin's usual move (14.55 %); normal drift in its direction +0.99 %, total +0.48 %; 193 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001999 on the check half (2022 onward) against +0.003262 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d`
Measure: `measure.py`
