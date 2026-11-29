---
plan: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d
idea: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-day return after Sunday bars with forecast > 0: 0.0113827; t of the mean: 6.01612 (threshold: t >= 2 with slope > 0 (confirm), t <= -2 (reject), on at least 100 cases)
- Supporting check: OLS slope of excess 3-day return on forecast: 0.000893137, passed: True
- Counts: cases: 2369
- Decided by: Mean excess 3-day return positive with t >= 2 on at least 100 cases and a positive slope.
- Reading: A Sunday bar is one whose next calendar day is a Monday (UTC), a case needs close[t+3] in the same window, and the coin's mean 3-day return is taken on the non-overlapping grid 0, 3, 6, ... of all its windows pooled; fewer than 100 cases is reported as not observable.
- Size: unusual move +1.31 % (t 2.34, the cases of one day together: 312 days) per case over 3 bars, 0.142 of the coin's usual move (9.27 %); normal drift in its direction +0.39 %, total +1.70 %; 2030 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d.md`
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b2_weekend-fall-rebounds-monday-tuesday.b1_weekend-fall-three-day-rebound.d2_weekend-fall-after-decline_1d`
Measure: `measure.py`
