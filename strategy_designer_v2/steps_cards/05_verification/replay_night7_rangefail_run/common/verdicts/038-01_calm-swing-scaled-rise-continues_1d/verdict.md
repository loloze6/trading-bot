---
plan: 038-01_calm-swing-scaled-rise-continues_1d
idea: 038-01_calm-swing-scaled-rise-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (8518 of 8518; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar excess return on forecast (grid bars with forecast > 0): 0.000548085; OLS slope t, date-clustered: 0.930134 (threshold: confirm if slope t >= 2 and mean excess return > 0; reject if slope t <= -2; else inconclusive; at least 100 grid cases with forecast > 0)
- Supporting check: mean 5-bar excess return on grid bars > 0: -0.000223205, passed: False
- Counts: grid cases with forecast > 0: 1711, dates of those cases: 375
- Decided by: Slope t = 0.93 lies between -2 and 2: inconclusive by the plan's rule. No effect (common/verdicts.md): t in the idea's direction +0.930 (below 1), 375 cases (30 needed).
- Reading: Situation = raw scaled_rise value > 0 (a 5-day rise) with forecast > 0 (long), falling back to the in-window 5-day price return sign where the raw value is not recorded; the coin's mean 5-bar return is the mean of its non-overlapping grid returns (positions 0,5,10,... of each window) over all its windows; the grid is not filtered by regime beyond forecast > 0; 'cases on the same date pooled' is read as a date-clustered standard error of the OLS slope (per-date sums of centred-forecast x residual, with G/(G-1) correction); the plan's 'fewer than 100 grid cases' minimum is reported as not observable.
- Size: unusual move +0.24 % (t 0.57, the cases of one day together: 849 days) per case over 5 bars, 0.017 of the coin's usual move (11.28 %); normal drift in its direction +0.52 %, total +0.76 %; 2128 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.930 (below 1), 375 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/038-01_calm-swing-scaled-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/038-01_calm-swing-scaled-rise-continues_1d`
Measure: `measure.py`
