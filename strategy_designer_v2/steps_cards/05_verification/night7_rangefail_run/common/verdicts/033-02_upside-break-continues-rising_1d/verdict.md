---
plan: 033-02_upside-break-continues-rising_1d
idea: 033-02_upside-break-continues-rising
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move per long bet (return minus coin's normal 5-bar drift): 0.0335815; t of the mean, cases pooled by day: 4.31384 (threshold: confirm: mean > 0 with day-pooled t >= 2 and graded-size check passes; reject: mean < 0 with t <= -2)
- Supporting check: graded size: mean unusual move of cases with forecast above the cases' median minus that at or below: 0.0271181, passed: True
- Counts: distinct case days: 636, cases: 1072
- Decided by: The mean unusual move is above 0 with t >= 2 and the graded-size check passes.
- Reading: Bets are rises of the positive forecast of at least 2 points from its lowest level since the last bet (reset to 0 when flat), the first bet in each 5-bar cell counted from each window's first row; the normal drift is the mean of each coin's non-overlapping 5-bar returns on that grid over all windows; the t sums deviations per signal day (UTC date) with a D/(D-1) correction; the plan's 'fewer than 30 distinct case days' is applied as a minimum count, giving 'not observable'.
- Size: unusual move +3.36 % (t 4.32, the cases of one day together: 636 days) per case over 5 bars, 0.228 of the coin's usual move (12.26 %); normal drift in its direction +0.79 %, total +4.15 %; 1072 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_rangefail_run/plans/033-02_upside-break-continues-rising_1d.md`
Record: `steps_cards/04_backtest/night7_rangefail_run/common/backtests/033-02_upside-break-continues-rising_1d`
Measure: `measure.py`
