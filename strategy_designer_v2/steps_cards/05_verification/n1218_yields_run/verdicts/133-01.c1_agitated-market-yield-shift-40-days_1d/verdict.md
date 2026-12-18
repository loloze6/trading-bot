---
plan: 133-01.c1_agitated-market-yield-shift-40-days_1d
idea: 133-01.c1_agitated-market-yield-shift-40-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (8019 of 8019; 90 % needed).
Evidence:
- Main measure: mean over dates of the daily sum of (forecast/10) x (40-bar return minus coin's mean 40-bar return): 0.212809; t of the mean over dates: 0.932731 (threshold: confirm: mean of daily sums > 0 with t >= 2.0; reject: mean < 0 with t <= -2.0; at least 30 distinct case dates)
- Supporting check: none
- Counts: distinct case dates: 52, cases: 189
- Decided by: The t of the mean of the daily sums is between -2.0 and +2.0 (or undefined), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.933 (below 1), 52 cases (30 needed).
- Reading: The coin's mean 40-bar return is the mean over all its windows' non-overlapping 40-bar grid returns (every grid bar, whatever its forecast), dates are the case bars' UTC days, and fewer than 30 dates is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move -1.74 % (t -0.36, the cases of one day together: 84 days) per case over 40 bars, -0.045 of the coin's usual move (37.98 %); normal drift in its direction -0.39 %, total -2.12 %; 225 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.933 (below 1), 52 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-01.c1_agitated-market-yield-shift-40-days_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-01.c1_agitated-market-yield-shift-40-days_1d`
Measure: `measure.py`
