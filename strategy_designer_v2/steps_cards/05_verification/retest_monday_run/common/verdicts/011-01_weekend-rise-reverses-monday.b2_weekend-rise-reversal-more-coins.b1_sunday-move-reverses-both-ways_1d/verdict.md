---
plan: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways_1d
idea: 011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of forecast x drift-adjusted 2-bar return over Sunday-close cases: 0.0556621; t of the mean: 5.38258 (threshold: confirm: mean > 0 with t >= 2 over >= 200 cases and size check passes; reject: mean < 0 with t <= -2 over >= 200 cases)
- Supporting check: largest third minus smallest third, mean drift-adjusted 2-bar return in forecast direction: 0.00654347, passed: True
- Counts: cases: 7821, smallest third cases: 2607, largest third cases: 2607
- Decided by: The mean forecast-weighted drift-adjusted 2-bar return is positive with t >= 2 over at least 200 cases and the size check passes.
- Reading: The situation is a bar opening on Sunday UTC with forecast sign opposite to its 1-day return (raw value, or close-to-close if missing); cases need a 2-bar return inside the window; each coin's drift is the mean of its non-overlapping 2-bar returns on a grid from each window's first row; thirds are formed by sorting cases by |forecast| (stable order, ties by position) and splitting into three near-equal groups; the size check compares the mean of sign(forecast) x drift-adjusted return, largest third minus smallest third.
- Size: unusual move +0.54 % (t 2.31, the cases of one day together: 547 days) per case over 2 bars, 0.074 of the coin's usual move (7.64 %); normal drift in its direction +0.01 %, total +0.56 %; 6565 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_monday_run/plans/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways_1d.md`
Record: `steps_cards/04_backtest/retest_monday_run/common/backtests/011-01_weekend-rise-reverses-monday.b2_weekend-rise-reversal-more-coins.b1_sunday-move-reverses-both-ways_1d`
Measure: `measure.py`
