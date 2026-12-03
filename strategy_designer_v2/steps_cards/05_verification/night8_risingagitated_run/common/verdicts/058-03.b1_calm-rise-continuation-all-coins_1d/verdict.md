---
plan: 058-03.b1_calm-rise-continuation-all-coins_1d
idea: 058-03.b1_calm-rise-continuation-all-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 5-bar excess return (vs coin's mean 5-bar return) on forecast, grid bars with forecast > 0: 0.00189734; slope t, clustered by day: 2.73659 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases with forecast above 0: 855, distinct days: 285
- Decided by: Confirm rule met: the slope is positive with t >= 2.
- Reading: The coin's mean 5-bar return is the mean over the same non-overlapping 5-bar grid of all its windows; the slope's t uses an OLS with intercept and standard errors clustered by UTC day of the signal bar (CR1 small-sample correction); the plan's 'fewer than 100 cases or 30 days' rule is applied as the minimum counts (status 'not observable').
- Size: unusual move +0.98 % (t 1.74, the cases of one day together: 585 days) per case over 5 bars, 0.086 of the coin's usual move (11.57 %); normal drift in its direction +0.64 %, total +1.62 %; 1002 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night8_risingagitated_run/plans/058-03.b1_calm-rise-continuation-all-coins_1d.md`
Record: `steps_cards/04_backtest/night8_risingagitated_run/common/backtests/058-03.b1_calm-rise-continuation-all-coins_1d`
Measure: `measure.py`
