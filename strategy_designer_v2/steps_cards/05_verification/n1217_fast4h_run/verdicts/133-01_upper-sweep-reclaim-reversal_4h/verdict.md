---
plan: 133-01_upper-sweep-reclaim-reversal_4h
idea: 133-01_upper-sweep-reclaim-reversal
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move of short bets, signed short: -0.000762521; t of the mean, cases clustered by day: -1.25234 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move above-median |forecast| minus below-median: 0.000417556, passed: True
- Counts: cases: 10601, distinct days: 2911
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.252 (below 1), 10601 cases (30 needed).
- Reading: A case is the first short bet (a fall of the forecast of at least 2 points from its least-short level since the last short bet, reset at flat or side change) in each 3-bar grid cell of a window, its return taken from that bar's close; the day-clustered t sums deviations per UTC day with a D/(D-1) correction; cases exactly at the median |forecast| belong to neither half; a shortfall of the minimum counts is reported as 'not observable'.
- Size: unusual move -0.08 % (t -1.25, the cases of one day together: 2911 days) per case over 3 bars, -0.018 of the coin's usual move (3.81 %); normal drift in its direction -0.08 %, total -0.16 %; 10601 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.252 (below 1), 10601 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01_upper-sweep-reclaim-reversal_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01_upper-sweep-reclaim-reversal_4h`
Measure: `measure.py`
