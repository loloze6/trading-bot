---
plan: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d
idea: 077-01.b1.b1.b2_largest-swing-scaled-rises-carry
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1477 of 1477; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move of the cases: 0.00531474; t of the mean, cases of one day taken together: 0.40366 (threshold: confirm: mean > 0 with t >= 2 (and top-minus-bottom > 0); reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half mean unusual move (by forecast): 0.0501408, passed: True
- Counts: cases: 182, distinct days: 146
- Decided by: Inconclusive: t is between -2 and 2 (or not computable). No effect (common/verdicts.md): t in the idea's direction +0.404 (below 1), 182 cases (30 needed).
- Reading: Cases are bets (forecast rise of >= 2 points from its lowest level on its side since the last bet, 0 after a flat) on choppy-calm bars, the first one per 7-bar grid cell of each window, with a full 7-bar return inside the window; drift is the coin's mean 7-bar return on the non-overlapping grid of all its windows; t is clustered by UTC day with a G/(G-1) correction; top and bottom halves are the n//2 cases with the largest and smallest forecast (the middle case dropped when n is odd); a minimum count not reached gives 'not observable' as the workflow requires.
- Size: unusual move +0.53 % (t 0.41, the cases of one day together: 146 days) per case over 7 bars, 0.012 of the coin's usual move (13.11 %); normal drift in its direction +0.74 %, total +1.27 %; 182 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.404 (below 1), 182 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/077-01.b1.b1.b2_largest-swing-scaled-rises-carry_1d`
Measure: `measure.py`
