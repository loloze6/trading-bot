---
plan: 040-01_agitated-daily-fall-next-day-rebound_1d
idea: 040-01_agitated-daily-fall-next-day-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of (next-day return minus coin mean daily return) on forecast, bars with forecast > 0: 0.000389533; OLS slope t, day-clustered standard errors: 1.74236 (threshold: slope t >= 2 (with supporting mean > 0) confirms; slope t <= -2 rejects)
- Supporting check: mean next-day return minus coin mean daily return on bars with forecast > 0: 0.00186774, passed: True
- Counts: bars with forecast > 0 across all coins and windows: 8853, days: 2086
- Decided by: The slope's t is between -2 and 2 (inconclusive rule).
- Reading: The regression has an intercept and its slope t uses cluster-robust (sandwich) standard errors with cases grouped by UTC day and the usual G/(G-1)*(N-1)/(N-K) correction; the coin's mean daily return is the mean of all its 1-bar returns over all its windows, and the 1-bar horizon makes every bar its own non-overlapping case.
- Size: unusual move +0.14 % (t 0.79, the cases of one day together: 1577 days) per case over 1 bars, 0.028 of the coin's usual move (4.79 %); normal drift in its direction +0.11 %, total +0.25 %; 5844 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.742 (not below 1), 2086 cases (30 needed)
Plan: `steps_cards/03_test_plan/night7_chopreversal_run/plans/040-01_agitated-daily-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_chopreversal_run/common/backtests/040-01_agitated-daily-fall-next-day-rebound_1d`
Measure: `measure.py`
