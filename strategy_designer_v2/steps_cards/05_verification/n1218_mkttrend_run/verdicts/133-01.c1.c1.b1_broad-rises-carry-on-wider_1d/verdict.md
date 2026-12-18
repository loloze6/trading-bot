---
plan: 133-01.c1.c1.b1_broad-rises-carry-on-wider_1d
idea: 133-01.c1.c1.b1_broad-rises-carry-on-wider
fit: exact
status: no effect
---
Situation check: 93 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-day excess return on grid bars with forecast > 0: 0.00125201; t of the mean, cases of one day summed: 0.412622 (threshold: confirm: mean > 0 with t >= 2 and top third > bottom third; reject: mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean excess return (by forecast): 0.0121736, passed: True
- Counts: distinct days carrying in-regime cases: 577, in-regime grid cases: 4551
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.413 (below 1), 577 cases (30 needed).
- Reading: Situation recomputed from the coin's and other coins' closes (mean of available coins' daily log moves summed over 3 bars, breadth = share up minus share down over 3 bars), active bars where it cannot be computed (first 3 bars of a window) left out; excess return = grid 3-bar return minus the coin's mean grid 3-bar return over all its windows; t clustered by UTC day (deviations summed per day, G/(G-1) correction); thirds split by forecast rank (stable sort, np.array_split).
- Size: unusual move -0.09 % (t -0.32, the cases of one day together: 664 days) per case over 3 bars, -0.008 of the coin's usual move (9.32 %); normal drift in its direction +0.42 %, total +0.34 %; 5483 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.413 (below 1), 577 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.b1_broad-rises-carry-on-wider_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.b1_broad-rises-carry-on-wider_1d`
Measure: `measure.py`
