---
plan: 107-02.b1.e1_steady-rise-five-day-continuation_1d
idea: 107-02.b1.e1_steady-rise-five-day-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (436 of 436; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar forward return minus coin's mean 5-bar return on the forecast: 0.00157922; OLS slope t: 2.64753 (threshold: confirm if t >= 2 and supporting forecast slope > 0; reject if t <= -2; else inconclusive)
- Supporting check: forecast slope with the past 20-bar return added as regressor: 0.00111398, passed: True
- Counts: non-overlapping in-regime cases: 499, coins: 12
- Decided by: Confirm rule: slope t is 2 or more and the forecast's slope stays above 0 with the past 20-bar return added.
- Reading: Cases are bars at grid positions 0,5,10,... of each window with a full 5-bar forward return in the window and regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 5-bar return is over all its grid bars of all windows; one pooled OLS with intercept over all coins; the supporting regression drops cases without 20 prior bars in the window; the plan's minimum-count clause is reported as 'not observable'.
- Size: unusual move +0.70 % (t 0.61, the cases of one day together: 87 days) per case over 5 bars, 0.068 of the coin's usual move (11.34 %); normal drift in its direction +0.75 %, total +1.45 %; 90 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0001925 on the check half (2022 onward) against +0.001579 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r08_run/plans/107-02.b1.e1_steady-rise-five-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r08_run/backtests/107-02.b1.e1_steady-rise-five-day-continuation_1d`
Measure: `measure.py`
