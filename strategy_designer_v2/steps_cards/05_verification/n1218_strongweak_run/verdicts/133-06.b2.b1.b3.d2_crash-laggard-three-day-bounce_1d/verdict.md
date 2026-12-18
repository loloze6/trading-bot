---
plan: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d
idea: 133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return of cases (coin return minus its normal 3-bar drift): 0.0117484; t of the mean, cases of one day summed: 1.7469 (threshold: confirm: mean > 0 with day-clustered t >= 2 and check passing; reject: mean < 0 with t <= -2)
- Supporting check: mean excess return above-median forecast minus below-median: 0.000639467, passed: True
- Counts: distinct crash days carrying cases: 316, cases: 1047
- Decided by: The t of the mean excess 3-bar return lies between -2 and 2.
- Reading: A case is the first bet (forecast rise of at least 2 points on the long side) in each 3-bar grid cell of a window, its return taken from the bet bar's close; the t sums deviations per UTC day with a G/(G-1) correction; the plan's 'fewer than 30 distinct crash days' is applied as the minimum count; cases at the median forecast are left out of the supporting check.
- Size: unusual move +1.17 % (t 1.75, the cases of one day together: 316 days) per case over 3 bars, 0.117 of the coin's usual move (9.00 %); normal drift in its direction +0.35 %, total +1.53 %; 1047 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.747 (not below 1), 316 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3.d2_crash-laggard-three-day-bounce_1d`
Measure: `measure.py`
