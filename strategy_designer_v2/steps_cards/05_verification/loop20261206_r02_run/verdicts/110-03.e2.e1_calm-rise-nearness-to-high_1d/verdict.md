---
plan: 110-03.e2.e1_calm-rise-nearness-to-high_1d
idea: 110-03.e2.e1_calm-rise-nearness-to-high
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3175 of 3175; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast (day-clustered): 0.00439799; slope t, day-clustered: 2.10454 (threshold: confirm: t >= 2 with top-minus-bottom third > 0; reject: t <= -2; else inconclusive)
- Supporting check: top minus bottom third mean excess 10-bar return: 0.0672887, passed: True
- Counts: grid cases in the regime: 299, days: 133, active bars: 3175
- Decided by: The slope's t is 2 or more and the top-minus-bottom-third difference is above 0.
- Reading: Regime bars are grid bars with regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 10-bar return is over its non-overlapping grid in all windows; grid cases without a recorded post_pipeline_value are left out; the slope's t uses day-clustered standard errors with the usual G/(G-1)*(N-1)/(N-2) correction; thirds are cut by the forecast-sorted order with numpy array_split.
- Size: unusual move +0.94 % (t 0.69, the cases of one day together: 198 days) per case over 10 bars, 0.057 of the coin's usual move (16.91 %); normal drift in its direction +1.73 %, total +2.67 %; 264 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002603 on the check half (2022 onward) against +0.004398 on every window
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-03.e2.e1_calm-rise-nearness-to-high_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-03.e2.e1_calm-rise-nearness-to-high_1d`
Measure: `measure.py`
