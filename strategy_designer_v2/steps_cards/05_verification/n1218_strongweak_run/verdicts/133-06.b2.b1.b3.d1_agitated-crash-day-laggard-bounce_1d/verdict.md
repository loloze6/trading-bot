---
plan: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d
idea: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (371 of 371; 90 % needed).
Evidence:
- Main measure: mean excess next-day return of long forecast-rise cases (coin return minus coin's mean daily return): 0.00354441; t of the mean, cases of one day summed: 0.526287 (threshold: confirm: mean > 0 with day-clustered t >= 2 and deeper-fall half beats shallower half; reject: mean < 0 with t <= -2)
- Supporting check: deeper-fall half mean excess minus shallower-fall half mean excess (split at median market move): 0.021978, passed: True
- Counts: distinct case days: 135, cases: 296
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.526 (below 1), 135 cases (30 needed).
- Reading: Situation = market mean log move of all run coins <= -0.05 and the coin's raw lag < 0 with a long forecast, active bars without a previous bar in the window are left out of the share; cases are every bar where the forecast rises >= 2 points above its lowest long level since the last bet (reset at flat), not filtered by regime columns; the day-clustered t uses a D/(D-1) correction; the deeper half is cases with market move strictly below the median, the rest the shallower half; fewer than 30 case days is reported as not observable.
- Size: unusual move +0.35 % (t 0.53, the cases of one day together: 135 days) per case over 1 bars, 0.073 of the coin's usual move (5.25 %); normal drift in its direction +0.07 %, total +0.43 %; 296 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.526 (below 1), 135 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d`
Measure: `measure.py`
