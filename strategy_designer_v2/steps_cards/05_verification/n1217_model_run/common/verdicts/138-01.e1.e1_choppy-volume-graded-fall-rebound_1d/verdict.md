---
plan: 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d
idea: 138-01.e1.e1_choppy-volume-graded-fall-rebound
fit: exact
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6281 of 6281; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 2-day forward return on forecast, choppy down-day cases: 0.00143305; OLS t, clustered by day: 3.14968 (threshold: confirm: slope > 0 with t >= 2 and top-third mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 2-day return of top-third forecast cases: 0.0121164, passed: True
- Counts: independent cases: 3012, distinct days: 980, top-third cases: 1004
- Decided by: The slope is positive with t >= 2 and the top-third cases have a mean excess return above 0.
- Reading: Situation check uses the in-window close-to-close return (active first bars of a window, whose previous close is not in the window, are left out of the share); a case is a bar on positions 0,2,4,... of each window with forecast > 0, regime_trend == 'choppy', a 1-day return below 0 and close[t+2] in the same window; the coin's mean 2-day return is taken over all its grid bars of all windows; the slope's t is OLS with standard errors clustered by calendar day (CR1 correction); the top third is the cases whose forecast is at or above the 2/3 quantile of the cases' forecasts; the plan's 'fewer than 100 cases or 60 days' is applied as the minimum counts, giving 'not observable'.
- Size: unusual move +0.49 % (t 2.23, the cases of one day together: 1505 days) per case over 2 bars, 0.067 of the coin's usual move (7.41 %); normal drift in its direction +0.26 %, total +0.75 %; 3919 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d`
Measure: `measure.py`
