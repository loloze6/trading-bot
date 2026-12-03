---
plan: 103-01.g2_wide-cluster-short-lift_1d
idea: 103-01.g2_wide-cluster-short-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1434 of 1434; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar return on forecast (choppy calm grid cases): 0.000958525; slope t (OLS): 2.49877 (threshold: slope t >= 2 with positive supporting difference confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess return forecast>0 minus forecast 0 (Welch t 2.13): 0.0120876, passed: True
- Counts: grid cases in regime: 909, grid cases with forecast > 0: 462, grid cases with forecast 0: 447
- Decided by: The slope's t is 2.50 (>= 2) and the supporting difference is above 0.
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'choppy' and regime_agitation 'calm' and a full 3-bar forward return; the coin's mean is over all its grid 3-bar returns in all windows regardless of regime; the slope uses all such cases; the plan's 'fewer than 100 -> inconclusive' is reported as 'not observable'.
- Size: unusual move +0.85 % (t 1.59, the cases of one day together: 305 days) per case over 3 bars, 0.087 of the coin's usual move (8.36 %); normal drift in its direction +0.31 %, total +1.16 %; 409 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0008951 on the check half (2022 onward) against +0.0009585 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g2_wide-cluster-short-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g2_wide-cluster-short-lift_1d`
Measure: `measure.py`
