---
plan: 020-01_resistance-retest-turns-down.b1_breakout-through-repeated-resistance.b1_breakout-through-resistance-more-coins.b2_thirty-day-return-continuation_1d
idea: 020-01_resistance-retest-turns-down.b1_breakout-through-repeated-resistance.b1_breakout-through-resistance-more-coins.b2_thirty-day-return-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of coin-excess 10-bar forward return on forecast (non-overlapping grid): 0.00107029; OLS slope t: 4.82818 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: none
- Counts: grid cases with a recorded forecast: 5364
- Decided by: Confirm rule met: the slope is positive with t >= 2.
- Reading: Grid bars are positions 0, 10, 20, ... of each window with a 10-bar forward return inside the window; the coin's mean is the mean of these grid returns over all its windows; every grid bar with a non-missing forecast (zeros included) enters an OLS regression with an intercept; and the plan's 300-case minimum is applied as 'not observable'.
- Size: unusual move +1.43 % (t 2.85, the cases of one day together: 1504 days) per case over 10 bars, 0.071 of the coin's usual move (16.74 %); normal drift in its direction -0.01 %, total +1.41 %; 4617 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night3_levels_run/plans/020-01_resistance-retest-turns-down.b1_breakout-through-repeated-resistance.b1_breakout-through-resistance-more-coins.b2_thirty-day-return-continuation_1d.md`
Record: `steps_cards/04_backtest/night3_levels_run/common/backtests/020-01_resistance-retest-turns-down.b1_breakout-through-repeated-resistance.b1_breakout-through-resistance-more-coins.b2_thirty-day-return-continuation_1d`
Measure: `measure.py`
