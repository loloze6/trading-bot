---
plan: 077-01.b1.b1.b1_extreme-swing-scaled-moves-carry_1d
idea: 077-01.b1.b1.b1_extreme-swing-scaled-moves-carry
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4195 of 4195; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean signed unusual 7-day move: 0.00749632; t of weighted mean, cases of one day together: 0.726948 (threshold: confirm: > 0 with t >= 2 (day-clustered); reject: < 0 with t <= -2)
- Supporting check: growth: mean signed unusual move, top third minus bottom third of |forecast| (Welch t >= 1): 0.446222, passed: False
- Counts: grid cases: 584, distinct days: 191
- Decided by: The weighted mean's t lies between -2 and 2 (or its sign disagrees with t), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.727 (below 1), 584 cases (30 needed).
- Reading: Situation bars are bars where the raw swing-scaled 14-day move (last_history_value, or the 14-day return from prices when not recorded) is non-zero, with the expected side its sign (the cubic dead zone only shrinks, never zeroes, a non-zero move), and active bars whose side cannot be determined are left out; thirds are the floor(n/3) cases with the largest and smallest |forecast|, compared on their unweighted mean signed unusual move; the weighted mean's t uses day-clustered deviations w*(s - mean) summed per day with a G/(G-1) correction; the coin's mean 7-day return is taken on the same grid over all its windows.
- Size: unusual move +1.03 % (t 1.50, the cases of one day together: 356 days) per case over 7 bars, 0.081 of the coin's usual move (12.93 %); normal drift in its direction +0.11 %, total +1.14 %; 517 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.727 (below 1), 584 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/077-01.b1.b1.b1_extreme-swing-scaled-moves-carry_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/077-01.b1.b1.b1_extreme-swing-scaled-moves-carry_1d`
Measure: `measure.py`
