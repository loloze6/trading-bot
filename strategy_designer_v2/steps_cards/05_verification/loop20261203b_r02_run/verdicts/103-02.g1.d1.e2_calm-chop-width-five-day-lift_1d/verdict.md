---
plan: 103-02.g1.d1.e2_calm-chop-width-five-day-lift_1d
idea: 103-02.g1.d1.e2_calm-chop-width-five-day-lift
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: slope of excess 5-day return on forecast (choppy-calm grid bars, coins pooled): 0.00115304; OLS slope t: 1.94075 (threshold: t >= 2 (with positive top-third-minus-flat) confirms; t <= -2 rejects)
- Supporting check: mean excess 5-day return, top third of positive forecasts minus forecast 0: 0.0214523, passed: True
- Counts: grid cases in the regime: 537, grid cases with a positive forecast: 268
- Decided by: The slope's t is between -2 and 2.
- Reading: The coin's mean 5-day return is taken on the non-overlapping grid of all its windows and all bars; the top third is positive-forecast grid cases at or above their 2/3 quantile; the plan's minimum counts, when unmet, give 'not observable' as the workflow requires.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.941 (not below 1), 268 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.e2_calm-chop-width-five-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.e2_calm-chop-width-five-day-lift_1d`
Measure: `measure.py`
