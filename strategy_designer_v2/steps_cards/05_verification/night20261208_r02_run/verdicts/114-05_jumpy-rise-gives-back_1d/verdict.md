---
plan: 114-05_jumpy-rise-gives-back_1d
idea: 114-05_jumpy-rise-gives-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: weighted mean unusual 14-bar give-back (short direction), weight abs(forecast): -0.0107088; ordinary t of the weighted mean, cases summed per day: -0.724464 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; else inconclusive; at least 150 distinct days)
- Supporting check: mean give-back, top third abs(forecast) minus bottom third: 0.0422187, passed: True
- Counts: independent cases (distinct days): 222, grid cases: 1041
- Decided by: t is between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -0.724 (below 1), 222 cases (30 needed).
- Reading: Situation = raw TopGainsShareOfRise value > 0 (a positive 28-day gain) with forecast < 0 on active bars; normal drift = the coin's mean 14-bar return on the 0,14,28,... grid of all its windows; t = weighted mean over its standard error with weighted deviations summed per UTC day (n_days/(n_days-1) correction); thirds = cases sorted by abs(forecast), floor(n/3) cases in the top and bottom thirds, unweighted means.
- Size: unusual move -1.19 % (t -1.26, the cases of one day together: 733 days) per case over 14 bars, -0.045 of the coin's usual move (20.26 %); normal drift in its direction -2.50 %, total -3.69 %; 1210 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.724 (below 1), 222 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-05_jumpy-rise-gives-back_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-05_jumpy-rise-gives-back_1d`
Measure: `measure.py`
