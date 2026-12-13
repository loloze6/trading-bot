---
plan: 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d
idea: 127-01.e1.e1.e1_rising-above-mean-volume-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5709 of 5709; 90 % needed).
Evidence:
- Main measure: OLS slope t of excess 3-day return on vol_ratio post_pipeline_value: 3.16765; OLS slope t: 3.16765 (threshold: confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2)
- Supporting check: mean excess return top third minus bottom third by forecast: 0.0224785, passed: True
- Counts: independent cases: 1849
- Decided by: The slope's t is 2 or more and the top-minus-bottom third difference is positive.
- Reading: The situation is rebuilt as close > SMA(20) of closes within each window (the detector's ma20 is not recorded), long side = forecast > 0, and active bars whose SMA(20) cannot be computed (first 19 bars of a window) are left out of the agreement. Cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a recorded vol_ratio post_pipeline_value; the coin's mean 3-day return is over all its grid bars in all windows; thirds are floor(n/3) cases at each end sorted by post_pipeline_value; the plan's 100-case minimum gives 'not observable' when unmet.
- Size: unusual move +0.11 % (t 0.30, the cases of one day together: 1035 days) per case over 3 bars, 0.008 of the coin's usual move (9.12 %); normal drift in its direction +0.49 %, total +0.60 %; 1688 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +1.719 on the check half (2022 onward) against +3.168 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d`
Measure: `measure.py`
