---
plan: 110-03.e2.e1_calm-rise-nearness-to-high_1d
idea: 110-03.e2.e1_calm-rise-nearness-to-high
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (5068 of 5068; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast (day-clustered): 0.0039036; slope t, day-clustered: 2.38311 (threshold: confirm: t >= 2 with top-minus-bottom third > 0; reject: t <= -2; else inconclusive)
- Supporting check: top minus bottom third mean excess 10-bar return: 0.0504878, passed: True
- Counts: grid cases in the regime: 482, days: 167, active bars: 5068
- Decided by: The slope's t is 2 or more and the top-minus-bottom-third difference is above 0.
- Reading: Regime bars are grid bars with regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 10-bar return is over its non-overlapping grid in all windows; grid cases without a recorded post_pipeline_value are left out; the slope's t uses day-clustered standard errors with the usual G/(G-1)*(N-1)/(N-2) correction; thirds are cut by the forecast-sorted order with numpy array_split.
- Size: unusual move +0.91 % (t 0.85, the cases of one day together: 286 days) per case over 10 bars, 0.051 of the coin's usual move (16.68 %); normal drift in its direction +1.49 %, total +2.40 %; 422 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-03.e2.e1_calm-rise-nearness-to-high_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/110-03.e2.e1_calm-rise-nearness-to-high_1d`
Measure: `measure.py`
