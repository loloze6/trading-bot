---
plan: 103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d
idea: 103-02.d1.e2_agitated-uptrend-twenty-day-strength
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3229 of 3229; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 10-bar forward return on forecast (regime grid bars, zeros included): 0.00223359; OLS slope t: 2.0743 (threshold: confirm: slope > 0 with t >= 2 (and supporting check, >= 30 forecast>0 cases); reject: slope < 0 with t <= -2 (>= 30 forecast>0 cases))
- Supporting check: mean excess 10-bar return of forecast>0 grid cases > 0: 0.0111388, passed: True
- Counts: grid cases in regime: 552, grid cases with forecast > 0: 317
- Decided by: Positive slope with t >= 2, mean excess return of forecast>0 cases above 0, and at least 30 such cases.
- Reading: Situation = raw scaled 20-day return > 0 (long side), falling back to the in-window 20-bar return sign where the raw value is unrecorded; grid = rows 0,10,20,... of each window with a full 10-bar forward return; regime = regime_trend 'rising' and regime_agitation 'agitated'; normal drift = mean of the coin's non-overlapping 10-bar grid returns over all its windows; slope t = ordinary OLS t; fewer than 30 forecast>0 cases is reported as 'not observable' per the minimum-count rule.
- Size: unusual move +0.52 % (t 0.35, the cases of one day together: 264 days) per case over 10 bars, 0.037 of the coin's usual move (14.98 %); normal drift in its direction +1.33 %, total +1.85 %; 391 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/103-02.d1.e2_agitated-uptrend-twenty-day-strength_1d`
Measure: `measure.py`
