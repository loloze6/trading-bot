---
plan: 107-01_up-day-share-continuation_1d
idea: 107-01_up-day-share-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: slope of 10-day forward return (minus coin mean) on forecast, in-regime 10-bar grid, pooled: 0.00203909; OLS slope t: 1.52849 (threshold: confirm: slope t >= 2 with supporting check passing; reject: slope t <= -2)
- Supporting check: book Sharpe minus holding Sharpe on regime days, before costs: 0.237465, passed: True
- Counts: grid cases in the regime: 299, grid cases with a forecast above 0: 185
- Decided by: The slope's t lies between -2 and 2: inconclusive by the plan's rule.
- Reading: The regime is bars with regime_trend 'rising' and regime_agitation 'calm'. The grid is positions 0, 10, 20 of each window with a full 10-bar forward return, kept when in regime. The coin's mean 10-day return is taken on the same grid over all its windows and all its bars. The slope's t is the ordinary least-squares t of the pooled regression with an intercept. The supporting check compares Sharpes of daily means over in-regime coin-days of position x next-close return against the coin's next-close return.
- Size: unusual move -0.10 % (t -0.07, the cases of one day together: 165 days) per case over 10 bars, -0.001 of the coin's usual move (16.91 %); normal drift in its direction +1.72 %, total +1.62 %; 207 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.528 (not below 1), 185 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01_up-day-share-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01_up-day-share-continuation_1d`
Measure: `measure.py`
