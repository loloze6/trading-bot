---
plan: 034-01.b1_nearness-to-high-10-days_1d
idea: 034-01.b1_nearness-to-high-10-days
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (15222 of 15222; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar excess return on forecast (in-profile grid cases): 0.00551807; OLS slope t: 5.15859 (threshold: confirm: slope t >= 2 with top-minus-bottom third > 0; reject: slope t <= -2)
- Supporting check: mean excess 10-bar return, top third minus bottom third by forecast: 0.043659, passed: True
- Counts: grid cases inside the profile: 1474, distinct grid days: 294
- Decided by: The slope's t is 2 or more and the top-minus-bottom difference is positive.
- Reading: Expected side = sign(standardised near_high + 10) rebuilt from last_history_value (post_pipeline_value where under 60 recorded past values); in-profile grid cases are grid bars (positions 0,10,20,... per window) where near_high is recorded; the coin's mean 10-bar return is over all its grid bars in all windows; thirds are the n//3 lowest and highest forecasts; the plan's minimum counts are reported as 'not observable'.
- Size: unusual move +2.83 % (t 3.97, the cases of one day together: 757 days) per case over 10 bars, 0.175 of the coin's usual move (16.68 %); normal drift in its direction +0.27 %, total +3.10 %; 1328 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/034-01.b1_nearness-to-high-10-days_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/034-01.b1_nearness-to-high-10-days_1d`
Measure: `measure.py`
