---
plan: 061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d
idea: 061-01.g1.d1.d1_calm-big-rise-convex-follow-through
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (313 of 313; 90 % needed).
Evidence:
- Main measure: mean excess 5-day return of long cases over the coin's mean 5-day return: 0.00524664; t of the mean, cases of one day together: 0.762322 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases (and slope > 0); reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: least-squares slope of excess 5-day return on forecast > 0: 0.000939553, passed: True
- Counts: cases: 211, days: 173
- Decided by: The t lies between -2 and 2 (or is not computable): inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.762 (below 1), 211 cases (30 needed).
- Reading: A case is a long bet (forecast rising at least 2 points from its lowest level since its last bet, from 0 after flat), taken once per 5-bar grid cell of its window at the cell's first bet bar, its forecast being that bar's forecast, and cases whose 5-bar return leaves the window are dropped; the coin's mean 5-day return is over the grid returns of all its windows, and the clustered t uses per-UTC-day summed deviations with a G/(G-1) correction.
- Size: unusual move +0.52 % (t 0.76, the cases of one day together: 173 days) per case over 5 bars, 0.052 of the coin's usual move (10.60 %); normal drift in its direction +0.63 %, total +1.15 %; 211 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.762 (below 1), 211 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/backtests/061-01.g1.d1.d1_calm-big-rise-convex-follow-through_1d`
Measure: `measure.py`
