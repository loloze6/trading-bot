---
plan: 133-01_broad-fall-coin-rebounds_1d
idea: 133-01_broad-fall-coin-rebounds
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move after long cases (return minus coin's mean non-overlapping 5-bar return): -0.00198457; t of the mean, cases of one day pooled (deviations summed per day): -0.478109 (threshold: confirm: mean > 0 with t >= 2 over >= 30 independent days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 independent days)
- Supporting check: mean unusual move, top half by forecast minus bottom half (> 0): 0.0137324, passed: True
- Counts: independent days: 786, cases: 3549
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.478 (below 1), 3549 cases (30 needed).
- Reading: Each grid cell of 5 rows (positions 0,5,10,... per window) counts once, at its first bet bar (a rise of the positive forecast of >= 2 points from its lowest level since the last bet, from 0 after a flat or side change), with the return from that bar's close over 5 bars inside the window; the t uses day-clustered deviations with a D/(D-1) correction; halves are the n//2 highest and n//2 lowest forecasts (middle case dropped when odd); fewer than 30 independent days is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move -0.20 % (t -0.48, the cases of one day together: 786 days) per case over 5 bars, -0.011 of the coin's usual move (12.20 %); normal drift in its direction +0.70 %, total +0.51 %; 3549 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.478 (below 1), 3549 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-01_broad-fall-coin-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01_broad-fall-coin-rebounds_1d`
Measure: `measure.py`
