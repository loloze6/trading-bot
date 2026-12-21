---
plan: 133-01.c1.g2_heavy-volume-high-break-continues_4h
idea: 133-01.c1.g2_heavy-volume-high-break-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move per case, long: 0.00125964; t of the mean, cases of one day pooled: 1.86385 (threshold: positive with t >= 2 (and supporting check) to confirm; negative with t <= -2 to reject)
- Supporting check: mean unusual move above-median entry forecast minus below-median: 0.00373535, passed: True
- Counts: cases: 13546, distinct days: 2892
- Decided by: The day-pooled t lies between -2 and 2, which the plan calls inconclusive.
- Reading: A case is the first bet (forecast rise of at least 2 points from its low since the last bet, from 0 after a flat) in each 3-bar grid cell counted from each window's first row, needing a close 3 bars later in the same window; the drift is the coin's mean non-overlapping 3-bar return over all its windows; the day is the signal bar's UTC date and the day-pooled standard error uses the G/(G-1) correction; cases tied at the median forecast are left out of the supporting check; and the plan's minimum of 100 cases on 60 days, when not reached, gives 'not observable'.
- Size: unusual move +0.13 % (t 1.86, the cases of one day together: 2892 days) per case over 3 bars, 0.030 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.21 %; 13546 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.864 (not below 1), 13546 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2_heavy-volume-high-break-continues_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2_heavy-volume-high-break-continues_4h`
Measure: `measure.py`
