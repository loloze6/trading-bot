---
plan: 039-01_scaled-fall-next-day-rebound_1d
idea: 039-01_scaled-fall-next-day-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast (forecast > 0): 0.000298394; slope t, residuals summed per day (day-clustered): 2.12105 (threshold: confirm if t >= 2 (with top-fifth mean > 0); reject if t <= -2)
- Supporting check: mean next-day excess return, top fifth of forecast by coin: 0.00422575, passed: True
- Counts: down-day cases: 27715, distinct days: 3287, top-fifth cases: 5554
- Decided by: Confirm: the slope's t is 2 or more and the top-fifth mean excess return is above 0.
- Reading: Excess = next-day close-to-close return minus the coin's mean 1-day return over all its windows; the slope's t uses day-clustered standard errors (each day's score summed across coins); the top fifth is the coin's cases with forecast at or above its 80th percentile, pooled across coins; a 'down-day case' is a bar with forecast > 0 and a next-day return in the same window.
- Size: unusual move +0.06 % (t 0.49, the cases of one day together: 2707 days) per case over 1 bars, 0.010 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.19 %; 17956 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_panic_run/plans/039-01_scaled-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_panic_run/common/backtests/039-01_scaled-fall-next-day-rebound_1d`
Measure: `measure.py`
