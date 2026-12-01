---
plan: 035-01.b1_calm-market-nearness-to-high_1d
idea: 035-01.b1_calm-market-nearness-to-high
fit: exact
status: confirmed
---
Situation check: 97 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (14605 of 14605; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast: 0.00192583; slope t (day-clustered): 2.00958 (threshold: confirm t >= 2 with positive slope; reject t <= -2 with negative slope)
- Supporting check: top minus bottom tercile mean excess 5-bar return: 0.0130291, passed: True
- Counts: grid cases: 2853, distinct days: 465
- Decided by: The slope is positive with t >= 2 and the top-minus-bottom tercile difference is above 0 (confirm rule).
- Reading: The forecast's side is rebuilt as (standardised near_high + standardised offset)/2 from last_history_value (prices where unrecorded, post_pipeline_value where a window lacks 20 past values); cases are grid bars at positions 0,5,10,... of each window where near_high is recorded, normal drift is the coin's mean non-overlapping 5-bar return over all its windows, the slope t is OLS with day-clustered (CR1) errors, terciles are pooled thirds of cases ranked by forecast, and fewer than 200 cases or 100 days is 'not observable' per the workflow.
- Size: unusual move +0.88 % (t 2.46, the cases of one day together: 876 days) per case over 5 bars, 0.074 of the coin's usual move (11.38 %); normal drift in its direction +0.19 %, total +1.07 %; 1812 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.0005397 on the check folds against +0.001926 on every fold
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/035-01.b1_calm-market-nearness-to-high_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/035-01.b1_calm-market-nearness-to-high_1d`
Measure: `measure.py`
