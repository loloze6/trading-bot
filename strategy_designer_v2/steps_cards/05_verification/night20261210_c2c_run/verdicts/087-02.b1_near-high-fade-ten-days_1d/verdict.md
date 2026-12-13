---
plan: 087-02.b1_near-high-fade-ten-days_1d
idea: 087-02.b1_near-high-fade-ten-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (503 of 503; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 10-bar move (return minus coin's normal 10-bar drift, short side): -0.0166705; t of the mean, cases of one day pooled: -0.864299 (threshold: confirm: mean > 0 with t >= 2 (and nearer-minus-farther > 0); reject: mean < 0 with t <= -2)
- Supporting check: nearer-half minus farther-half mean unusual move (split at median gap): -0.00475005, passed: False
- Counts: independent cases: 97, days: 70
- Decided by: The t of the mean short-side unusual move lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction -0.864 (below 1), 97 cases (30 needed).
- Reading: The situation checked is the plan's near-high rule only (gap >= -1 swing, short side), from the recorded gap or recomputed from closes where missing; a case is the first short bet (a rise of the short forecast of at least 2 points) in each 10-bar grid cell with a full 10-bar return in its window; the minimum of 30 independent cases counts these cases; the day-pooled t uses per-day summed deviations with a D/(D-1) correction; the nearer half is the cases with gap at or above the median gap, the farther half those below.
- Size: unusual move -1.67 % (t -0.87, the cases of one day together: 70 days) per case over 10 bars, -0.121 of the coin's usual move (16.18 %); normal drift in its direction -1.09 %, total -2.75 %; 97 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.864 (below 1), 97 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/087-02.b1_near-high-fade-ten-days_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/087-02.b1_near-high-fade-ten-days_1d`
Measure: `measure.py`
