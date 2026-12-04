---
plan: 107-02.b1.e1_steady-rise-five-day-continuation_1d
idea: 107-02.b1.e1_steady-rise-five-day-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (715 of 715; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar forward return minus coin's mean 5-bar return on the forecast: 0.000852821; OLS slope t: 1.58615 (threshold: confirm if t >= 2 and supporting forecast slope > 0; reject if t <= -2; else inconclusive)
- Supporting check: forecast slope with the past 20-bar return added as regressor: 0.000348856, passed: True
- Counts: non-overlapping in-regime cases: 762, coins: 21
- Decided by: Inconclusive rule: slope t lies between -2 and 2.
- Reading: Cases are bars at grid positions 0,5,10,... of each window with a full 5-bar forward return in the window and regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 5-bar return is over all its grid bars of all windows; one pooled OLS with intercept over all coins; the supporting regression drops cases without 20 prior bars in the window; the plan's minimum-count clause is reported as 'not observable'.
- Size: unusual move +1.41 % (t 1.24, the cases of one day together: 137 days) per case over 5 bars, 0.103 of the coin's usual move (11.28 %); normal drift in its direction +0.75 %, total +2.15 %; 156 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.586 (not below 1), 762 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.b1.e1_steady-rise-five-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/common/backtests/107-02.b1.e1_steady-rise-five-day-continuation_1d`
Measure: `measure.py`
