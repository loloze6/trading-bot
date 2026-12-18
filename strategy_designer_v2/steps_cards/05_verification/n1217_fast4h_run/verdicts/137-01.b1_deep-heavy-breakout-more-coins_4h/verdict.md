---
plan: 137-01.b1_deep-heavy-breakout-more-coins_4h
idea: 137-01.b1_deep-heavy-breakout-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move after long bets (return minus coin's normal 3-bar drift): 0.00126857; t of the mean, cases grouped by day: 1.761 (threshold: confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean unusual move by signal-bar forecast (Welch t): 0.00188477, passed: True
- Counts: cases: 11847, distinct days: 2782
- Decided by: Inconclusive: the mean unusual move's t lies between -2 and 2 and no reject rule is met.
- Reading: Situation = close above the highest high of the 6 prior bars of the same window (the component's raw value > 0 used only on a window's first 6 bars, bars where neither is computable left out), expected side long (forecast > 0); a case is the first bet (forecast rise of >= 2 points above its lowest level since the last bet, from 0 after a flat) in each 3-bar grid cell of a window, the drift is the mean non-overlapping 3-bar return of the coin over all its windows, the day-clustered t uses the per-day sums of deviations with a D/(D-1) correction, thirds are floor(n/3) cases by sorted forecast, and fewer than 100 cases or 100 days gives 'not observable'.
- Size: unusual move +0.13 % (t 1.76, the cases of one day together: 2782 days) per case over 3 bars, 0.031 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.21 %; 11847 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.761 (not below 1), 11847 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/137-01.b1_deep-heavy-breakout-more-coins_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-01.b1_deep-heavy-breakout-more-coins_4h`
Measure: `measure.py`
