---
plan: 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d
idea: 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2192 of 2192; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on scaled_rise post-pipeline value: 0.00321233; slope t, day-clustered SE: 1.89969 (threshold: t >= 2 confirms (with supporting difference > 0); t <= -2 rejects)
- Supporting check: mean excess return, top third of forecast minus forecast 0: 0.041124, passed: True
- Counts: cases: 375, cases with a forecast above 0: 208, days: 136
- Decided by: The slope's t lies between -2 and 2.
- Reading: Cases are grid bars (0, 10, 20, ... of each window) read rising and calm with a full 10-bar forward return and a recorded post_pipeline_value, which serves as the case's forecast; 'cases of one day summed together' is a day-clustered standard error for the OLS slope (with a G/(G-1) correction); the coin's mean 10-bar return uses all its grid bars over all windows; the top third is the ceil(n/3) highest-forecast cases, keeping only those above 0.
- Size: unusual move -0.73 % (t -0.66, the cases of one day together: 219 days) per case over 10 bars, -0.061 of the coin's usual move (14.98 %); normal drift in its direction +1.35 %, total +0.61 %; 310 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.900 (not below 1), 208 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/common/backtests/063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d`
Measure: `measure.py`
