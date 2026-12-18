---
plan: 133-01.c1.c1_broad-rises-carry-on_1d
idea: 133-01.c1.c1_broad-rises-carry-on
fit: exact
status: inconclusive
---
Situation check: 94 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess 3-day return of cases: 0.00408785; t of the weighted mean, cases grouped by day: 1.08034 (threshold: confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2)
- Supporting check: mean excess return above-median forecast minus below-median: 0.000599466, passed: True
- Counts: cases: 4551, distinct days: 577
- Decided by: The t lies between -2 and 2 (or the sign and t do not meet a rule).
- Reading: Cases are grid bars (positions 0,3,6,... of each window, with t+3 inside it) with forecast > 0; the coin's mean 3-day return is over its grid samples in all windows; the day-grouped t is a cluster-robust t of the weighted mean (weighted deviations summed per UTC day); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow; situation breadth computed from in-window closes, with the detector's 'trending' slot where it cannot be.
- Size: unusual move -0.09 % (t -0.32, the cases of one day together: 664 days) per case over 3 bars, -0.008 of the coin's usual move (9.32 %); normal drift in its direction +0.42 %, total +0.34 %; 5483 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.080 (not below 1), 4551 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1_broad-rises-carry-on_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1_broad-rises-carry-on_1d`
Measure: `measure.py`
