---
plan: 034-01.b1_nearness-to-high-10-days_1d
idea: 034-01.b1_nearness-to-high-10-days
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (12220 of 12220; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar excess return on forecast (in-profile grid cases): 0.00728947; OLS slope t: 4.94914 (threshold: confirm: slope t >= 2 with top-minus-bottom third > 0; reject: slope t <= -2)
- Supporting check: mean excess 10-bar return, top third minus bottom third by forecast: 0.0520966, passed: True
- Counts: grid cases inside the profile: 1185, distinct grid days: 204
- Decided by: The slope's t is 2 or more and the top-minus-bottom difference is positive.
- Reading: Expected side = sign(standardised near_high + 10) rebuilt from last_history_value (post_pipeline_value where under 60 recorded past values); in-profile grid cases are grid bars (positions 0,10,20,... per window) where near_high is recorded; the coin's mean 10-bar return is over all its grid bars in all windows; thirds are the n//3 lowest and highest forecasts; the plan's minimum counts are reported as 'not observable'.
- Size: unusual move +2.51 % (t 2.95, the cases of one day together: 590 days) per case over 10 bars, 0.144 of the coin's usual move (16.12 %); normal drift in its direction +0.21 %, total +2.72 %; 1076 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.005195 on the check folds against +0.007289 on every fold
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/034-01.b1_nearness-to-high-10-days_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/034-01.b1_nearness-to-high-10-days_1d`
Measure: `measure.py`
