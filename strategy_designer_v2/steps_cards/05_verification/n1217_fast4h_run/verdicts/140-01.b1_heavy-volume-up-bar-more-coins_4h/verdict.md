---
plan: 140-01.b1_heavy-volume-up-bar-more-coins_4h
idea: 140-01.b1_heavy-volume-up-bar-more-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 6-bar return per case (bet), net of the coin's normal 6-bar drift, before costs: 0.00258008; t of the mean, cases summed per day: 2.24186 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope on forecast > 0 with t >= 2; reject: mean t <= -2 or slope t <= -2)
- Supporting check: OLS slope of excess return on forecast, t clustered by day: 0.00053559, passed: True
- Counts: distinct days with cases: 2869, cases: 8718
- Decided by: Confirm rule: positive mean excess return with t >= 2 and positive slope on forecast size with t >= 2.
- Reading: Situation = close above the prior close in the same window and volume / mean of the 30 prior bars >= 2 (ratio taken as exp of the recorded log component where present, else recomputed from volumes), long side = forecast > 0, active bars whose situation cannot be computed (window start) left out of the agreement; a case is the first bet (forecast rise >= 2 from its lowest long level since the last bet, from 0 after flat) in each 6-bar grid cell of its window, its return taken from the signal bar's close over 6 bars inside the window, minus the coin's mean 6-bar return on the non-overlapping grid of all its windows; t's cluster by UTC day of the signal bar with a G/(G-1) correction; fewer than 100 days is reported as 'not observable' per the workflow.
- Size: unusual move +0.26 % (t 2.24, the cases of one day together: 2869 days) per case over 6 bars, 0.039 of the coin's usual move (5.50 %); normal drift in its direction +0.19 %, total +0.45 %; 8718 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001439 on the check half (2022 onward) against +0.00258 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01.b1_heavy-volume-up-bar-more-coins_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1_heavy-volume-up-bar-more-coins_4h`
Measure: `measure.py`
