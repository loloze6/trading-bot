---
plan: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound_1d
idea: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of drift-adjusted 3-day return on Sunday forecast: 0.0016474; OLS slope t: 6.22434 (threshold: confirm: slope > 0 with t >= 2 (and mean drift-adjusted return > 0); reject: slope < 0 with t <= -2; at least 100 cases)
- Supporting check: mean drift-adjusted 3-day return of cases > 0: 0.00630572, passed: True
- Counts: cases: 3860, coins: 25
- Decided by: The slope is positive with t >= 2 and the cases' mean drift-adjusted 3-day return is above 0.
- Reading: Sunday bars are those whose UTC timestamp is a Sunday; the situation is a Sunday with a negative raw 1-bar return (last_history_value, or the price return where missing) and a positive forecast; the coin's drift is the mean of non-overlapping 3-bar returns on each window's grid from its first row over all windows; cases need t+3 inside the window; the plan's 'fewer than 100 cases' is reported as not observable.
- Size: unusual move +0.95 % (t 2.04, the cases of one day together: 414 days) per case over 3 bars, 0.110 of the coin's usual move (9.06 %); normal drift in its direction +0.37 %, total +1.32 %; 3186 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d3_large-weekend-fall-rebound.b2_percent-weekend-fall-rebound_1d`
Measure: `measure.py`
