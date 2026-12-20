---
plan: 134-01_hourly-leaders-among-coins-stay-ahead_1h
idea: 134-01_hourly-leaders-among-coins-stay-ahead
fit: exact
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed excess 6-bar move of the coin against the market: None (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: none
- Counts: cases: 1, distinct days: 1
- Decided by: Minimum count not reached: fewer than 100 cases and cases on fewer than 30 distinct days.
- Reading: The rank24 situation is rebuilt as the within-window 24-bar mean of coin_rank minus 0.5 (bars of a window's first 23 rows, where it cannot be computed, are left out of the agreement); all coins present in the record are used together; the coin's mean is taken over every grid bar t of all its windows whose bar t+6 is in the same window; the day-clustered t sums the cases' deviations per UTC day of bar t, with standard error sqrt(D/(D-1) * sum of squared day sums) / n; the minimum counts (100 cases, 30 days) give 'not observable' when unmet.
- Size: unusual move -3.93 % (t -1.26, the cases of one day together: 2 days) per case over 6 bars, -2.024 of the coin's usual move (2.77 %); normal drift in its direction +0.03 %, total -3.90 %; 2 cases
Plan: `steps_cards/03_test_plan/market_trial3_run/plans/134-01_hourly-leaders-among-coins-stay-ahead_1h.md`
Record: `steps_cards/04_backtest/market_trial3_run/backtests/134-01_hourly-leaders-among-coins-stay-ahead_1h`
Measure: `measure.py`
