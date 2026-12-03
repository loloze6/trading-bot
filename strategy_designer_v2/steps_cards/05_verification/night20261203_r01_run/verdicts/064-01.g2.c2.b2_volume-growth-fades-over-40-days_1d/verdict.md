---
plan: 064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d
idea: 064-01.g2.c2.b2_volume-growth-fades-over-40-days
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: OLS slope of 40-bar excess return (over coin drift) on post_pipeline_value: 0.0107016; OLS slope t: 3.33884 (threshold: slope t >= 2 with supporting check passing confirms; t <= -2 rejects; minimum 30 grid cases)
- Supporting check: mean excess return, positive minus negative forecast cases: 0.272986, passed: True
- Counts: grid cases: 84, positive-forecast cases: 53, negative-forecast cases: 31
- Decided by: The slope's t is 2 or more, the positive-minus-negative excess difference is above 0, with at least 30 cases.
- Reading: Sample = bars at positions 0, 40, 80, ... of each window with forecast != 0 and a close 40 bars later in the same window, regressor = vol_growth post_pipeline_value (forecast where missing), drift = the coin's mean 40-bar return on the same non-overlapping grid over all its windows, slope t = slope / OLS standard error.
- Size: unusual move +1.54 % (t 0.39, the cases of one day together: 74 days) per case over 40 bars, 0.030 of the coin's usual move (31.37 %); normal drift in its direction +1.42 %, total +2.96 %; 97 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (20 cases, None days)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2.b2_volume-growth-fades-over-40-days_1d`
Measure: `measure.py`
