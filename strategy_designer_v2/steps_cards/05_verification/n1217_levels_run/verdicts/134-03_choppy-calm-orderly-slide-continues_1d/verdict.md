---
plan: 134-03_choppy-calm-orderly-slide-continues_1d
idea: 134-03_choppy-calm-orderly-slide-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1342 of 1342; 90 % needed).
Evidence:
- Main measure: mean excess short 10-bar return of short bets (before costs): 0.00391417; t of the mean, cases summed per day: 0.326071 (threshold: confirm if t >= 2 (with supporting check > 0); reject if t <= -2)
- Supporting check: larger-half minus smaller-half excess short return (split at median |forecast|): -0.023503, passed: False
- Counts: cases: 161, distinct days: 134
- Decided by: The t of the mean excess short return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.326 (below 1), 161 cases (30 needed).
- Reading: A case is the first short bet in each 10-bar grid cell, counted from each window's first row, where a bet is a rise of the short forecast of at least 2 points from its lowest level since the last bet. The drift is the coin's mean 10-bar return on that grid over all its windows. The t uses a day-clustered standard error with a G/(G-1) correction. The larger half is the cases with |forecast| strictly above the median, and the smaller half is the rest. The plan's 'fewer than 30 cases or days' rule is reported as not observable.
- Size: unusual move +0.39 % (t 0.33, the cases of one day together: 134 days) per case over 10 bars, 0.033 of the coin's usual move (16.70 %); normal drift in its direction -0.90 %, total -0.51 %; 161 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.326 (below 1), 161 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/134-03_choppy-calm-orderly-slide-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/134-03_choppy-calm-orderly-slide-continues_1d`
Measure: `measure.py`
