---
plan: 096-01_rejected-high-shadow-decline_1d
idea: 096-01_rejected-high-shadow-decline
fit: exact
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (145 of 145; 90 % needed).
Evidence:
- Main measure: mean sign-flipped drift-removed 3-bar return after a new short bet: -0.0166943; t of the mean, same-day cases summed: -1.54292 (threshold: confirm: mean > 0 with t >= 2 and Spearman > 0; reject: t <= -2)
- Supporting check: Spearman(|forecast|, drift-removed fall) > 0: -0.103299, passed: False
- Counts: cases: 128, distinct days: 114
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.543 (below 1), 128 cases (30 needed).
- Reading: A case is the first short bet (forecast magnitude rising >= 2 from its lowest level since the last bet, reset to 0 when flat) in each 3-bar grid cell of a window counted from its first row, its return taken from that bet's close, the drift being the coin's mean non-overlapping 3-bar return over all its windows, and the t clusters cases by UTC day with a G/(G-1) correction.
- Size: unusual move -1.67 % (t -1.55, the cases of one day together: 114 days) per case over 3 bars, -0.216 of the coin's usual move (8.36 %); normal drift in its direction -0.45 %, total -2.12 %; 128 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.543 (below 1), 128 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/096-01_rejected-high-shadow-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/096-01_rejected-high-shadow-decline_1d`
Measure: `measure.py`
