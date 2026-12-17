---
plan: 133-01.c1.g1_far-close-above-high-continues_4h
idea: 133-01.c1.g1_far-close-above-high-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move over 3 bars per case, long direction, before costs: 0.000844369; t of the mean, cases summed per day: 1.24678 (threshold: confirm: mean > 0 with day-clustered t >= 2 and top-minus-bottom half > 0; reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half forecast mean unusual move: 0.00136658, passed: True
- Counts: independent cases: 13056, distinct days: 2906
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation taken as close above the max high of the 6 prior rows of the same window (raw break_depth > 0 where fewer than 6 prior rows exist), long side; a case is the first bet bar (forecast rise >= 2 points from its low since the last bet, from 0 after flat) in each 3-row grid cell of a window; forecast size is the forecast at that bar, halves are the lower and upper floor(n/2) cases by forecast with the median case left out when n is odd; t clusters deviations by the signal bar's UTC day; the plan's minimum of 100 cases on 60 days is applied as 'not observable'.
- Size: unusual move +0.08 % (t 1.25, the cases of one day together: 2906 days) per case over 3 bars, 0.019 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.17 %; 13056 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.247 (not below 1), 13056 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g1_far-close-above-high-continues_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g1_far-close-above-high-continues_4h`
Measure: `measure.py`
