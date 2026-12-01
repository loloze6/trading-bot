---
plan: 045-01_rising-market-late-week-gain_1d
idea: 045-01_rising-market-late-week-gain
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (1506 of 1506; 90 % needed).
Evidence:
- Main measure: mean excess position gain per day (position x (next-day return - coin mean), summed across coins per day): 0.00982846; t of the mean (day sums): 2.6099 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 distinct days with a position)
- Supporting check: slope of excess next-day return on forecast: 0.000545939, passed: True
- Counts: distinct days with a position: 484, position bars (coin-days): 1374
- Decided by: The mean excess position gain is above 0 with t >= 2 and the slope on the forecast is above 0.
- Reading: The situation is read as 'the coming bar (this bar's start + 1 day, UTC) is a Friday or Saturday', i.e. a Thursday or Friday close, with a long (positive) forecast. The rising regime is left to code, as the task says. Bars with a position are rows with a non-zero, non-missing postRebalance_current_allocation. The coin's mean daily return is the mean of all in-window close-to-close returns over all its windows. The main value and its t are the mean and ordinary t of the per-day sums of excess position gains across coins. The slope is an OLS fit of the per-case excess next-day return (unweighted) on the forecast.
- Size: unusual move +0.61 % (t 2.24, the cases of one day together: 315 days) per case over 1 bars, 0.129 of the coin's usual move (4.78 %); normal drift in its direction +0.12 %, total +0.73 %; 800 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.002623 on the check folds against +0.009828 on every fold
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/045-01_rising-market-late-week-gain_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/backtests/045-01_rising-market-late-week-gain_1d`
Measure: `measure.py`
