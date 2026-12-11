---
plan: 071-01.b1_post-plunge-up-day-next-fade_1d
idea: 071-01.b1_post-plunge-up-day-next-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (581 of 581; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day short gain over the coin's mean daily return: -0.000946647; t of the weighted mean, cases of one day summed: -0.268431 (threshold: confirm: > 0 with t >= 2 and supporting check passing; reject: < 0 with t <= -2)
- Supporting check: mean short gain, top third |forecast| minus bottom third: -0.00366498, passed: False
- Counts: cases: 578, cases (days): 298
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.268 (below 1), 298 cases (30 needed).
- Reading: Situation checked as a positive close-to-close day move, a negative raw prior_5d_return and a negative forecast, leaving out of the check active bars on a window's first row (no prior close inside the window); the minimum of 60 'cases (days)' is read as 60 distinct UTC days carrying cases and treated as a minimum count (not observable); the t uses per-day sums of weighted deviations from the weighted mean; the thirds are the floor(n/3) cases with the largest and smallest |forecast|, each compared on its unweighted mean short gain.
- Size: unusual move -0.09 % (t -0.31, the cases of one day together: 200 days) per case over 1 bars, -0.019 of the coin's usual move (4.77 %); normal drift in its direction -0.09 %, total -0.18 %; 352 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.268 (below 1), 298 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/071-01.b1_post-plunge-up-day-next-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/071-01.b1_post-plunge-up-day-next-fade_1d`
Measure: `measure.py`
