---
plan: 039-02_range-scaled-fall-rebound_1d
idea: 039-02_range-scaled-fall-rebound
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of next-day excess return on forecast, down-day bars: 0.000327452; OLS slope t, day-clustered: 2.29716 (threshold: confirm: slope > 0 with day-clustered t >= 2 (and top-quintile mean > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean next-day excess return, top quintile of forecast on down-day bars: 0.00453079, passed: True
- Counts: down-day cases: 27715, distinct days: 3287, top-quintile cases: 5543
- Decided by: Confirm rule: the slope is positive with t = 2.30 >= 2 and the top-quintile mean excess return is above 0.
- Reading: Down day from the 1-bar close return inside each window (raw component sign on a window's first bar); excess = next-day return minus the coin's mean 1-bar return over all its windows; slope by pooled OLS with a day-clustered (CR1, G/(G-1)) standard error; top quintile = down-day bars with forecast at or above the pooled 80th percentile; its t is the ordinary t of the mean, as the plan does not name one.
- Size: unusual move +0.06 % (t 0.47, the cases of one day together: 2703 days) per case over 1 bars, 0.010 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.19 %; 17967 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_panic_run/plans/039-02_range-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_panic_run/common/backtests/039-02_range-scaled-fall-rebound_1d`
Measure: `measure.py`
