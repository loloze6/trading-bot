---
plan: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d
idea: 103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar return on forecast (in-regime, non-overlapping grid): 0.00115304; OLS slope t: 1.94075 (threshold: confirm if slope t >= 2 (with top-third minus zero difference > 0); reject if slope t <= -2)
- Supporting check: mean excess 5-bar return, top third of positive forecasts minus forecast 0: 0.0214523, passed: True
- Counts: grid cases with a positive forecast: 268, grid cases with forecast 0: 269, in-regime grid cases: 537, top-third cases: 90
- Decided by: The slope's t is strictly between -2 and 2.
- Reading: Top third of positive forecasts taken as grid cases with forecast at or above the 2/3 quantile of the positive forecasts; the coin's mean 5-bar return is taken over its non-overlapping 5-bar grid of all bars in all its windows; in-regime means regime_trend 'choppy' and regime_agitation 'calm' on the grid bar.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.941 (not below 1), 90 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.b1.g1_calm-chop-wide-day-five-days_1d`
Measure: `measure.py`
