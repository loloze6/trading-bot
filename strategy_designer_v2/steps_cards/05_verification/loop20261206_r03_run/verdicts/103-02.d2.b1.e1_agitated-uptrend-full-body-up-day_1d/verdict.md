---
plan: 103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d
idea: 103-02.d2.b1.e1_agitated-uptrend-full-body-up-day
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2083 of 2083; 90 % needed).
Evidence:
- Main measure: slope of 5-bar forward return minus coin's normal 5-bar drift on forecast, at regime grid bars: 0.00105707; OLS slope t, day-clustered errors: 1.04586 (threshold: confirm: slope > 0 with day-clustered t >= 2 and bets' mean unusual move > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean unusual 5-bar move over bets (forecast rises >= 2, one per grid cell) above 0: -0.000553443, passed: False
- Counts: grid cases in the regime: 817, grid cases in the regime with forecast above 0: 402, days of the grid cases: 349, bets (one per grid cell): 789
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation = up day (raw up_share > 0, from prices where not recorded) with forecast > 0; normal drift = coin's mean non-overlapping 5-bar return over all its windows; regression pooled over coins with intercept, t from day-clustered sandwich errors (small-sample factor G/(G-1)*(N-1)/(N-K)); 'forecast above 0' counted at regime grid bars; bets = forecast rises >= 2 points from its lowest level since the last bet (from 0 after flat), first bet in each 5-bar grid cell of each window, all bets regardless of regime column; minimum counts not reached give 'not observable'.
- Size: unusual move -0.06 % (t -0.08, the cases of one day together: 454 days) per case over 5 bars, -0.002 of the coin's usual move (11.90 %); normal drift in its direction +0.67 %, total +0.62 %; 789 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.046 (not below 1), 349 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d2.b1.e1_agitated-uptrend-full-body-up-day_1d`
Measure: `measure.py`
