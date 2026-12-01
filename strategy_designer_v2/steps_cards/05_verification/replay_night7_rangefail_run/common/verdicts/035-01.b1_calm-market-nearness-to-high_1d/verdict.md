---
plan: 035-01.b1_calm-market-nearness-to-high_1d
idea: 035-01.b1_calm-market-nearness-to-high
fit: exact
status: inconclusive
---
Situation check: 97 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (17378 of 17378; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast: 0.00168795; slope t (day-clustered): 1.61901 (threshold: confirm t >= 2 with positive slope; reject t <= -2 with negative slope)
- Supporting check: top minus bottom tercile mean excess 5-bar return: 0.00972372, passed: True
- Counts: grid cases: 3375, distinct days: 507
- Decided by: The slope t lies between -2 and 2 (inconclusive rule).
- Reading: The forecast's side is rebuilt as (standardised near_high + standardised offset)/2 from last_history_value (prices where unrecorded, post_pipeline_value where a window lacks 20 past values); cases are grid bars at positions 0,5,10,... of each window where near_high is recorded, normal drift is the coin's mean non-overlapping 5-bar return over all its windows, the slope t is OLS with day-clustered (CR1) errors, terciles are pooled thirds of cases ranked by forecast, and fewer than 200 cases or 100 days is 'not observable' per the workflow.
- Size: unusual move +0.85 % (t 2.33, the cases of one day together: 966 days) per case over 5 bars, 0.073 of the coin's usual move (11.28 %); normal drift in its direction +0.15 %, total +1.00 %; 2066 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.619 (not below 1), 3375 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/035-01.b1_calm-market-nearness-to-high_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/035-01.b1_calm-market-nearness-to-high_1d`
Measure: `measure.py`
