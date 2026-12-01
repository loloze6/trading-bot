---
plan: 033-03.b2_rising-market-range-top-continuation_1d
idea: 033-03.b2_rising-market-range-top-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (6307 of 6307; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of 5-bar forward return minus normal drift on the forecast: 0.00103544; OLS slope t: 3.23631 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 cases)
- Supporting check: none
- Counts: non-overlapping in-profile cases: 1227
- Decided by: Confirmed on every fold, but the main measure points the other way on the check folds (A, D), the years step 7 does not explore: main measure -0.0001733 on the check folds against +0.001035 on every fold.
- Reading: The situation is graded over the whole range with no cut, so its side on a bar is the sign of the raw range position (above the middle long, below short); bars whose raw value cannot be read or rebuilt are left out of the agreement share. Cases are the grid bars (positions 0, 5, 10, ... of each window with a close 5 bars later in the same window) whose forecast is not zero; the normal drift is the coin's mean 5-bar return over all grid bars of all its windows; the slope is an OLS with intercept, and its t is slope over its standard error.
- Size: unusual move +0.44 % (t 0.90, the cases of one day together: 710 days) per case over 5 bars, 0.031 of the coin's usual move (10.60 %); normal drift in its direction +0.04 %, total +0.47 %; 1125 cases
- Direction check on folds A, D (the years step 7 does not explore): disagrees: main measure -0.0001733 on the check folds against +0.001035 on every fold
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.236 (not below 1), 1227 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/033-03.b2_rising-market-range-top-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/033-03.b2_rising-market-range-top-continuation_1d`
Measure: `measure.py`
