---
plan: 114-06_jumpy-fall-rebounds_1d
idea: 114-06_jumpy-fall-rebounds
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess 14-bar return of cases (forecast > 0): -0.013374; t of weighted mean, day-clustered: -1.18253 (threshold: confirm: > 0 with t >= 2 and high-minus-low > 0; reject: < 0 with t <= -2)
- Supporting check: mean excess return above minus below median forecast: -0.000707481, passed: False
- Counts: cases: 1100, distinct days: 207
- Decided by: t lies between -2 and 2, so the test is inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.183 (below 1), 1100 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 14, 28, ... of each window) with forecast > 0 and a close 14 bars later in the same window; the coin's holding mean is the mean of its non-overlapping 14-bar grid returns over all its windows; t is the weighted mean over a standard error clustered by UTC day (day sums of weighted deviations, G/(G-1) correction); the median split excludes cases equal to the median and compares unweighted means; the plan's 'fewer is inconclusive' minimum is reported as 'not observable'.
- Size: unusual move -0.39 % (t -0.46, the cases of one day together: 888 days) per case over 14 bars, -0.021 of the coin's usual move (20.26 %); normal drift in its direction +2.40 %, total +2.01 %; 1465 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.183 (below 1), 1100 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-06_jumpy-fall-rebounds_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-06_jumpy-fall-rebounds_1d`
Measure: `measure.py`
