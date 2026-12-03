---
plan: 031-01.g1_wide-day-low-close-rebounds_1d
idea: 031-01.g1_wide-day-low-close-rebounds
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess next-day return on forecast > 0 bars: 0.0125566; t of the mean, cases of one day summed: 3.95493 (threshold: mean > 0 with day-clustered t >= 2 confirms (with slope > 0); mean < 0 with t <= -2 rejects)
- Supporting check: OLS slope of excess next-day return on forecast: -0.00341399, passed: False
- Counts: cases: 1928, distinct case days: 658
- Decided by: t >= 2 but the slope on the forecast is not positive, which the plan calls inconclusive.
- Reading: The situation is recomputed from prices inside each window (20-bar mean range including the current bar); every bar with forecast > 0 is a case on the 1-bar grid; the coin's mean is over all its 1-day returns in all windows; the t clusters deviations per UTC day with a D/(D-1) correction; the plan's 'fewer than 30 distinct case days' is applied as the minimum count (not observable).
- Size: unusual move +1.25 % (t 4.02, the cases of one day together: 637 days) per case over 1 bars, 0.229 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +1.39 %; 1848 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.955 (not below 1), 658 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_indecision_run/plans/031-01.g1_wide-day-low-close-rebounds_1d.md`
Record: `steps_cards/04_backtest/night6_indecision_run/common/backtests/031-01.g1_wide-day-low-close-rebounds_1d`
Measure: `measure.py`
