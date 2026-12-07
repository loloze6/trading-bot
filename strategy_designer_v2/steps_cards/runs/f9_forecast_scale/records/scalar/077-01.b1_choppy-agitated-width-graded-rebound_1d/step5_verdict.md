---
plan: 077-01.b1_choppy-agitated-width-graded-rebound_1d
idea: 077-01.b1_choppy-agitated-width-graded-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (526 of 526; 90 % needed).
Evidence:
- Main measure: mean excess next-day return (return minus coin's mean daily return) on forecast > 0 bars: 0.00934255; t with same-day cases summed: 2.41719 (threshold: confirm: mean > 0 with t >= 2 and upper-minus-lower half > 0; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (split at median forecast): 0.0183605, passed: True
- Counts: cases: 518, distinct days: 334
- Decided by: The mean excess return is positive with t >= 2 and the upper half beats the lower half.
- Reading: Situation recomputed from prices as (high-low) / mean of the last 30 bars' (high-low) including the current bar >= 1 and (close-low)/(high-low) < 0.5, long side, over active bars where these can be computed inside the window (98 active bars in the first 29 bars of a window left out); cases are all bars with forecast > 0 and a next close in the same window, the coin's mean daily return is over all its next-day returns in all windows, the day-clustered t sums per-day deviations from the mean with a D/(D-1) correction, the upper half is forecast > median and the lower half forecast <= median, and too few cases give 'not observable' as the workflow requires.
- Size: unusual move +0.88 % (t 2.10, the cases of one day together: 295 days) per case over 1 bars, 0.181 of the coin's usual move (5.19 %); normal drift in its direction +0.13 %, total +1.01 %; 457 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/../../../../../tmp/f9/scalar/steps/03_test_plan/replay_night9_fallcalmwide_run/plans/077-01.b1_choppy-agitated-width-graded-rebound_1d.md`
Record: `steps_cards/../../../../../tmp/f9/scalar/steps/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-01.b1_choppy-agitated-width-graded-rebound_1d`
Measure: `measure.py`
