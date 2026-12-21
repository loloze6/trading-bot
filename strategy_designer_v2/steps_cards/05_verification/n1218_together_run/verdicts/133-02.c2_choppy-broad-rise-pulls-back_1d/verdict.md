---
plan: 133-02.c2_choppy-broad-rise-pulls-back_1d
idea: 133-02.c2_choppy-broad-rise-pulls-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (2174 of 2174; 90 % needed).
Evidence:
- Main measure: mean unusual 5-day move in the short direction: -0.00021141; t of the mean, cases summed per day: -0.0354638 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: t <= -2; otherwise inconclusive)
- Supporting check: upper minus lower half by |forecast| at signal, mean unusual move: 0.00847753, passed: True
- Counts: cases: 845, distinct days: 402
- Decided by: The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.035 (below 1), 845 cases (30 needed).
- Reading: Situation recomputed from closes inside each window (coin 3-bar return > 0 and share of other coins with a valid 3-bar return that rose > 0.5), active bars whose 3-bar history is not in the window left out of the agreement; a case is the first short bet (forecast magnitude rising >= 2 points above its lowest level since the last bet, reset to 0 when flat) in each 5-bar grid cell from each window's first row, dropped if the 5-bar return leaves the window; drift is the mean of the coin's non-overlapping 5-bar returns over all its windows; t uses the case deviations summed per UTC day (clustered standard error with G/(G-1) correction); the supporting split puts cases with |forecast| strictly above the median in the upper half and the rest in the lower half.
- Size: unusual move -0.02 % (t -0.04, the cases of one day together: 402 days) per case over 5 bars, -0.005 of the coin's usual move (12.20 %); normal drift in its direction -0.70 %, total -0.72 %; 845 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.035 (below 1), 845 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-02.c2_choppy-broad-rise-pulls-back_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c2_choppy-broad-rise-pulls-back_1d`
Measure: `measure.py`
