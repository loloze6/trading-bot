---
plan: 134-01_burst-rise-falls-back_1h
idea: 134-01_burst-rise-falls-back
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 48-bar move of short cases, in the short direction: -0.00034849; t, cases of one day as one piece of evidence: -0.201312 (threshold: positive with t >= 2 (confirm), negative with t <= -2 (reject))
- Supporting check: larger-|forecast| half mean unusual move minus smaller half's (passes if >= 0): -0.0001422, passed: False
- Counts: cases: 4769, distinct days: 2032
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.201 (below 1), 4769 cases (30 needed).
- Reading: Cases are short bets (forecast strength rising >= 2 points from its lowest level since the last bet, reset at flat/long), first one per 48-bar grid cell of each window, dropped when the 48-bar return leaves the window; drift is the mean of each coin's non-overlapping 48-bar grid returns over all windows; t uses day-clustered errors (deviations summed per UTC day of the signal, G/(G-1) correction); halves are the top and bottom n//2 cases by |forecast| (middle case dropped if n odd); the plan's 'fewer than 100 cases or 50 days' rule is reported as not observable.
- Size: unusual move -0.03 % (t -0.20, the cases of one day together: 2032 days) per case over 48 bars, -0.003 of the coin's usual move (8.19 %); normal drift in its direction -0.25 %, total -0.29 %; 4769 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.201 (below 1), 4769 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/134-01_burst-rise-falls-back_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-01_burst-rise-falls-back_1h`
Measure: `measure.py`
