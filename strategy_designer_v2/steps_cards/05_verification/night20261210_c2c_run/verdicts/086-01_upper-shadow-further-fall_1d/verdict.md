---
plan: 086-01_upper-shadow-further-fall_1d
idea: 086-01_upper-shadow-further-fall
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2483 of 2483; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-day return on abs forecast: -0.00146816; OLS slope t: -3.10386 (threshold: slope t <= -2 confirms (with supporting mean > 0); t >= +2 rejects; at least 50 non-overlapping cases)
- Supporting check: mean excess gain of the short: 0.00112577, passed: True
- Counts: non-overlapping cases: 809
- Decided by: The slope's t is -2 or less and the short's mean excess gain is above 0.
- Reading: All coins and windows present in the record are used; the size is abs(post_pipeline_value), falling back to abs(forecast) where it is missing; the coin's mean 3-day return is taken on every window's non-overlapping 3-bar grid over all its bars; a regime bar is regime_trend 'falling' and regime_agitation 'agitated'.
- Size: unusual move -0.36 % (t -0.75, the cases of one day together: 414 days) per case over 3 bars, -0.046 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -0.71 %; 769 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure -0.001788 on the check half (2022 onward) against -0.001468 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/086-01_upper-shadow-further-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/086-01_upper-shadow-further-fall_1d`
Measure: `measure.py`
