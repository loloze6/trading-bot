---
plan: 058-03.b1.d1_calm-rise-moderate-stretch_1d
idea: 058-03.b1.d1_calm-rise-moderate-stretch
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1759 of 1759; 90 % needed).
Evidence:
- Main measure: mean signed 5-day excess return (sign of forecast x (return - coin's normal 5-day drift)), regime bars with nonzero forecast: -0.00758227; t of the mean, cases of one day pooled: -1.01983 (threshold: confirm: t >= 2 with at least 100 cases and the giveback check passing; reject: t <= -2 with at least 100 cases)
- Supporting check: mean 5-day excess return of negative-forecast (extreme) cases below 0, with at least 20 such cases: 0.027672, passed: False
- Counts: cases: 352, extreme cases: 96, days of cases: 200
- Decided by: -2 < t < 2 with at least 100 cases: neither the confirm nor the reject rule is met. No effect (common/verdicts.md): t in the idea's direction -1.020 (below 1), 96 cases (30 needed).
- Reading: Expected side from the Fidelity: long where the close is above its 20-day SMA and the standardised distance x is below 1.5 times usual (x<15), short above it (x read from the stretch component's post-pipeline value, rebuilt from prices where not recorded); the normal drift is the coin's mean 5-day return on the non-overlapping grid of all its windows; the day-pooled t sums the deviations per UTC day with a D/(D-1) correction; the 100-case minimum applies always, the 20-extreme-case minimum only where the plan's rule uses it (main t >= 2).
- Size: unusual move -0.13 % (t -0.19, the cases of one day together: 312 days) per case over 5 bars, -0.012 of the coin's usual move (10.58 %); normal drift in its direction +0.49 %, total +0.36 %; 403 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.020 (below 1), 96 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d1_calm-rise-moderate-stretch_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/058-03.b1.d1_calm-rise-moderate-stretch_1d`
Measure: `measure.py`
