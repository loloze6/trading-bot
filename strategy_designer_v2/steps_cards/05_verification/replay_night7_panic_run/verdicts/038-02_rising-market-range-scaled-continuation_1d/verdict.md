---
plan: 038-02_rising-market-range-scaled-continuation_1d
idea: 038-02_rising-market-range-scaled-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (3266 of 3266; 90 % needed).
Evidence:
- Main measure: slope of excess 3-bar forward return on forecast (in-profile grid bars): 0.00137602; t, day-clustered SE: 2.87436 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; min 100 grid bars with forecast > 0)
- Supporting check: mean excess 3-bar return on grid bars with forecast > 0 above 0: 0.00490855, passed: True
- Counts: grid bars with forecast > 0: 1057, in-profile grid bars: 2059, days (clusters): 653
- Decided by: Positive slope with t >= 2, supporting check passed, with at least 100 grid bars with forecast > 0.
- Reading: Situation = recorded raw scaled_rise > 0 (recomputed from prices where unrecorded) with forecast > 0; holding mean = mean of each coin's non-overlapping 3-bar grid returns over all its windows; slope from OLS with intercept, t with day-clustered CR1 standard errors; grid bars with forecast > 0 counted among in-profile grid bars with a full 3-bar forward return.
- Size: unusual move +0.05 % (t 0.13, the cases of one day together: 640 days) per case over 3 bars, 0.005 of the coin's usual move (7.96 %); normal drift in its direction +0.35 %, total +0.40 %; 1136 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.0006218 on the check folds against +0.001376 on every fold
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/038-02_rising-market-range-scaled-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/backtests/038-02_rising-market-range-scaled-continuation_1d`
Measure: `measure.py`
