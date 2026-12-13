---
plan: 127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d
idea: 127-01.e1.e1.e1_rising-above-mean-volume-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (9246 of 9246; 90 % needed).
Evidence:
- Main measure: OLS slope t of excess 3-day return on vol_ratio post_pipeline_value: 3.87162; OLS slope t: 3.87162 (threshold: confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2)
- Supporting check: mean excess return top third minus bottom third by forecast: 0.0200981, passed: True
- Counts: independent cases: 2995
- Decided by: The slope's t is 2 or more and the top-minus-bottom third difference is positive.
- Reading: The situation is rebuilt as close > SMA(20) of closes within each window (the detector's ma20 is not recorded), long side = forecast > 0, and active bars whose SMA(20) cannot be computed (first 19 bars of a window) are left out of the agreement. Cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a recorded vol_ratio post_pipeline_value; the coin's mean 3-day return is over all its grid bars in all windows; thirds are floor(n/3) cases at each end sorted by post_pipeline_value; the plan's 100-case minimum gives 'not observable' when unmet.
- Size: unusual move +0.21 % (t 0.71, the cases of one day together: 1334 days) per case over 3 bars, 0.027 of the coin's usual move (9.06 %); normal drift in its direction +0.48 %, total +0.69 %; 2762 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/common/backtests/127-01.e1.e1.e1_rising-above-mean-volume-continuation_1d`
Measure: `measure.py`
