---
plan: 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d
idea: 058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3953 of 3953; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar forward return minus coin's mean 10-bar return on the forecast: 0.00104536; t of OLS slope, clustered by day: 1.17745 (threshold: confirm: slope > 0 with t >= 2 (and top third of |forecast| beats bottom third); reject: slope < 0 with t <= -2)
- Supporting check: top-third minus bottom-third |forecast| mean excess return in forecast's direction: 0.0116293, passed: True
- Counts: non-overlapping grid cases with a non-zero forecast: 375, days: 136, top third cases: 125, bottom third cases: 125
- Decided by: A slope with |t| < 2.
- Reading: Grid at positions 0,10,20,... of each window; coin's mean = mean of all its non-overlapping 10-bar grid returns over all windows; t = OLS slope with standard error clustered by UTC day (G/(G-1) correction); thirds = cases sorted by |forecast|, bottom and top n//3; the plan's 'else inconclusive' for too few cases is reported as 'not observable' per the workflow.
- Size: unusual move +0.17 % (t 0.20, the cases of one day together: 277 days) per case over 10 bars, 0.012 of the coin's usual move (14.98 %); normal drift in its direction +0.25 %, total +0.42 %; 427 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.177 (not below 1), 125 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b1.b1_convex-range-edge-continuation_1d`
Measure: `measure.py`
