---
plan: 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d
idea: 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1731 of 1731; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on scaled_rise post-pipeline value: 0.00392193; slope t, day-clustered SE: 2.35882 (threshold: t >= 2 confirms (with supporting difference > 0); t <= -2 rejects)
- Supporting check: mean excess return, top third of forecast minus forecast 0: 0.0572373, passed: True
- Counts: cases: 287, cases with a forecast above 0: 167, days: 132
- Decided by: The slope's t is 2 or more and the top-third minus zero-forecast difference is above 0.
- Reading: Cases are grid bars (0, 10, 20, ... of each window) read rising and calm with a full 10-bar forward return and a recorded post_pipeline_value, which serves as the case's forecast; 'cases of one day summed together' is a day-clustered standard error for the OLS slope (with a G/(G-1) correction); the coin's mean 10-bar return uses all its grid bars over all windows; the top third is the ceil(n/3) highest-forecast cases, keeping only those above 0.
- Size: unusual move +0.38 % (t 0.33, the cases of one day together: 179 days) per case over 10 bars, -0.000 of the coin's usual move (14.09 %); normal drift in its direction +1.62 %, total +2.00 %; 233 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002073 on the check half (2022 onward) against +0.003922 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues_1d`
Measure: `measure.py`
