---
plan: 132-01.b1_sharp-rally-fade-more-coins_1d
idea: 132-01.b1_sharp-rally-fade-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean unusual 3-day short gain after a scaled rise >= 2 in choppy agitated regime: 0.0115596; t of the mean, cases summed by day: 1.04032 (threshold: confirm: mean > 0 with t >= 2 (and upper half falls more); reject: mean < 0 with t <= -2)
- Supporting check: mean unusual short gain, upper half minus lower half of scaled rise: -0.0157755, passed: False
- Counts: case-days: 48, cases: 54
- Decided by: The t is between -2 and 2, which the plan calls inconclusive.
- Reading: A case is the first bar of each 3-bar grid cell (positions 0,3,6,... of each window) whose regime_trend is choppy and regime_agitation agitated with scaled rise >= 2 (recorded rally_fade raw value, recomputed from closes where not recorded) and with 3 bars ahead in its window; the drift is the coin's mean non-overlapping 3-bar return over all its windows; the median split puts cases strictly above the median in the upper half; 'case-days' are the distinct days carrying cases.
- Size: unusual move +1.16 % (t 1.05, the cases of one day together: 48 days) per case over 3 bars, 0.128 of the coin's usual move (8.81 %); normal drift in its direction -0.51 %, total +0.65 %; 54 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.040 (not below 1), 48 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-01.b1_sharp-rally-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-01.b1_sharp-rally-fade-more-coins_1d`
Measure: `measure.py`
