---
plan: 031-01.g1_sharp-drop-next-day-bounce_1d
idea: 031-01.g1_sharp-drop-next-day-bounce
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of next-bar excess return on forecast (forecast > 0 bars): 0.000298394; day-clustered t of slope: 2.12105 (threshold: slope > 0 with day-clustered t >= 2 confirms (with check); slope < 0 with t <= -2 rejects)
- Supporting check: forecast-weighted mean next-bar excess return, day-clustered t: 0.00211279, passed: False
- Counts: bars with forecast > 0: 27715, distinct days: 3287
- Decided by: Inconclusive: the slope meets the confirm rule but the supporting check fails.
- Reading: Every bar with forecast > 0 and a next bar in the same window is used; the coin's mean is the mean next-bar return over all its windows; clustered standard errors use the CR1 sandwich with the G/(G-1)*(N-1)/(N-K) correction; the plan's 'fewer is inconclusive' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move +0.06 % (t 0.49, the cases of one day together: 2707 days) per case over 1 bars, 0.010 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.19 %; 17956 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.121 (not below 1), 3287 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_longreversal_run/plans/031-01.g1_sharp-drop-next-day-bounce_1d.md`
Record: `steps_cards/04_backtest/night6_longreversal_run/common/backtests/031-01.g1_sharp-drop-next-day-bounce_1d`
Measure: `measure.py`
