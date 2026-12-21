---
plan: 103-01.g2_wide-cluster-short-lift_1d
idea: 103-01.g2_wide-cluster-short-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2791 of 2791; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar return on forecast (choppy calm grid cases): 0.000701978; slope t (OLS): 2.66288 (threshold: slope t >= 2 with positive supporting difference confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess return forecast>0 minus forecast 0 (Welch t 1.61): 0.00644173, passed: True
- Counts: grid cases in regime: 1835, grid cases with forecast > 0: 900, grid cases with forecast 0: 935
- Decided by: The slope's t is 2.66 (>= 2) and the supporting difference is above 0.
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'choppy' and regime_agitation 'calm' and a full 3-bar forward return; the coin's mean is over all its grid 3-bar returns in all windows regardless of regime; the slope uses all such cases; the plan's 'fewer than 100 -> inconclusive' is reported as 'not observable'.
- Size: unusual move +0.83 % (t 1.77, the cases of one day together: 491 days) per case over 3 bars, 0.091 of the coin's usual move (8.81 %); normal drift in its direction +0.32 %, total +1.15 %; 809 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g2_wide-cluster-short-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/103-01.g2_wide-cluster-short-lift_1d`
Measure: `measure.py`
