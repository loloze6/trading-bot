---
plan: 133-03.b1.b2.g1_calm-broken-low-continuation_1d
idea: 133-03.b1.b2.g1_calm-broken-low-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (9480 of 9480; 90 % needed).
Evidence:
- Main measure: mean short-direction 10-bar excess return per case (vs coin's mean 10-bar return): 0.009447; t of the mean, cases summed per day: 1.37541 (threshold: confirm t >= 2 (and slope > 0), reject t <= -2, over at least 30 independent cases)
- Supporting check: OLS slope of short excess on |forecast|: 0.000984652, passed: True
- Counts: cases: 824, independent cases (distinct days): 527
- Decided by: The t lies between -2 and 2, neither a confirm nor a reject.
- Reading: Bets are rises of the short forecast of >= 2 points (from its lowest level since the last bet, 0 after flat) counted only on bars whose regime_agitation is calm, first bet per 10-bar grid cell of each window, cases without 10 bars left in the window dropped; 'independent cases' is the number of distinct days the cases fall on, and the t uses day-clustered errors.
- Size: unusual move +0.94 % (t 1.38, the cases of one day together: 527 days) per case over 10 bars, 0.063 of the coin's usual move (16.70 %); normal drift in its direction -0.68 %, total +0.26 %; 824 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.375 (not below 1), 527 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b2.g1_calm-broken-low-continuation_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.g1_calm-broken-low-continuation_1d`
Measure: `measure.py`
