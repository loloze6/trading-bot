---
plan: 133-04.g1_rank-collapse-keeps-falling_1d
idea: 133-04.g1_rank-collapse-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-side excess 3-bar fall per case: 0.00142624; t of the mean, cases of the same day summed: 0.407545 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 cases over at least 30 distinct days)
- Supporting check: upper-half minus lower-half mean excess fall, split at median |forecast|: -0.00900357, passed: False
- Counts: cases: 1245, distinct days: 1114
- Decided by: Inconclusive rule: t between -2 and 2 (or not computable), meeting neither confirm nor reject. No effect (common/verdicts.md): t in the idea's direction +0.408 (below 1), 1245 cases (30 needed).
- Reading: A case is the first bar in each 3-bar grid cell (positions 0,3,6,... of each window) where the short forecast rises by at least 2 points from its lowest short level since the last such rise (from 0 after flat or long), cases with no 3-bar forward close in the window are dropped, the drift is the coin's mean non-overlapping 3-bar return over all its windows, the t uses day-clustered deviations with a J/(J-1) correction, and the upper half is |forecast| strictly above the median.
- Size: unusual move +0.14 % (t 0.41, the cases of one day together: 1114 days) per case over 3 bars, 0.021 of the coin's usual move (9.00 %); normal drift in its direction -0.44 %, total -0.30 %; 1245 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.408 (below 1), 1245 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-04.g1_rank-collapse-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-04.g1_rank-collapse-keeps-falling_1d`
Measure: `measure.py`
