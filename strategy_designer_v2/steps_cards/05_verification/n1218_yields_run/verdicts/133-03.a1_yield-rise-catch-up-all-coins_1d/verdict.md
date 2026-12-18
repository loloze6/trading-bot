---
plan: 133-03.a1_yield-rise-catch-up-all-coins_1d
idea: 133-03.a1_yield-rise-catch-up-all-coins
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-direction unusual 20-bar move on short-signal grid cells: 0.127987; t of the mean, cases summed per day: 18.4418 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 20 distinct case days)
- Supporting check: OLS slope of short-direction unusual move on |forecast| (fails if < 0 with t <= -2): 0.0286041, passed: True
- Counts: distinct case days: 2, cases: 6
- Decided by: Only 2 distinct case days, below the plan's minimum of 20.
- Reading: Cases are grid cells at positions 0, 20, 40, ... of each window with forecast < 0 at the starting bar and a close 20 bars later in the same window; the drift is the coin's mean return over all such grid cells of all its windows; t uses deviations summed per UTC day (clustered standard error); the slope's t is ordinary OLS; fewer than 20 case days gives 'not observable' per the workflow's minimum-count rule; a supporting check that cannot be computed does not count as passed.
- Size: unusual move +4.18 % (t 0.50, the cases of one day together: 18 days) per case over 20 bars, 0.126 of the coin's usual move (25.57 %); normal drift in its direction -2.88 %, total +1.30 %; 80 cases
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-03.a1_yield-rise-catch-up-all-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-03.a1_yield-rise-catch-up-all-coins_1d`
Measure: `measure.py`
