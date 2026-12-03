---
plan: 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d
idea: 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (4055 of 4055; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar forward return minus coin's mean 10-bar return on the forecast: 0.00203; t of OLS slope, clustered by day: 2.21044 (threshold: confirm: slope > 0 with t >= 2 (and top third of |forecast| beats bottom third); reject: slope < 0 with t <= -2)
- Supporting check: top-third minus bottom-third |forecast| mean excess return in forecast's direction: 0.031371, passed: True
- Counts: non-overlapping grid cases with a non-zero forecast: 387, days: 120, top third cases: 129, bottom third cases: 129
- Decided by: The slope is positive with t >= 2 and the top third of |forecast| earns more in its direction than the bottom third.
- Reading: Grid at positions 0,10,20,... of each window; coin's mean = mean of all its non-overlapping 10-bar grid returns over all windows; t = OLS slope with standard error clustered by UTC day (G/(G-1) correction); thirds = cases sorted by |forecast|, bottom and top n//3; the plan's 'else inconclusive' for too few cases is reported as 'not observable' per the workflow.
- Size: unusual move +1.35 % (t 1.58, the cases of one day together: 283 days) per case over 10 bars, 0.084 of the coin's usual move (15.50 %); normal drift in its direction +0.13 %, total +1.48 %; 441 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: too few cases on the check folds (87 cases, 70 days)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d`
Measure: `measure.py`
