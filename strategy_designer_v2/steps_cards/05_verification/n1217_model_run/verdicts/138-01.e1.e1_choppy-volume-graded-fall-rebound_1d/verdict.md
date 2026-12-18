---
plan: 138-01.e1.e1_choppy-volume-graded-fall-rebound_1d
idea: 138-01.e1.e1_choppy-volume-graded-fall-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 2-day forward return on forecast, choppy down-day cases: 0.0013857; OLS t, clustered by day: 3.20641 (threshold: confirm: slope > 0 with t >= 2 and top-third mean excess > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 2-day return of top-third forecast cases: 0.0110318, passed: True
- Counts: independent cases: 1669, distinct days: 834, top-third cases: 557
- Decided by: The slope is positive with t >= 2 and the top-third cases have a mean excess return above 0.
- Reading: Situation check uses the in-window close-to-close return (active first bars of a window, whose previous close is not in the window, are left out of the share); a case is a bar on positions 0,2,4,... of each window with forecast > 0, regime_trend == 'choppy', a 1-day return below 0 and close[t+2] in the same window; the coin's mean 2-day return is taken over all its grid bars of all windows; the slope's t is OLS with standard errors clustered by calendar day (CR1 correction); the top third is the cases whose forecast is at or above the 2/3 quantile of the cases' forecasts; the plan's 'fewer than 100 cases or 60 days' is applied as the minimum counts, giving 'not observable'.
- Size: unusual move +0.37 % (t 1.64, the cases of one day together: 1183 days) per case over 2 bars, 0.051 of the coin's usual move (7.40 %); normal drift in its direction +0.32 %, total +0.69 %; 2128 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0008109 on the check half (2022 onward) against +0.001386 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01.e1.e1_choppy-volume-graded-fall-rebound_1d`
Measure: `measure.py`
