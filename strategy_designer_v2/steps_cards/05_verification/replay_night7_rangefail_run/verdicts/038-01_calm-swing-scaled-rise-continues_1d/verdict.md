---
plan: 038-01_calm-swing-scaled-rise-continues_1d
idea: 038-01_calm-swing-scaled-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (7324 of 7324; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar excess return on forecast (grid bars with forecast > 0): 0.00089835; OLS slope t, date-clustered: 1.4672 (threshold: confirm if slope t >= 2 and mean excess return > 0; reject if slope t <= -2; else inconclusive; at least 100 grid cases with forecast > 0)
- Supporting check: mean 5-bar excess return on grid bars > 0: -0.00107179, passed: False
- Counts: grid cases with forecast > 0: 1475, dates of those cases: 342
- Decided by: Slope t = 1.47 lies between -2 and 2: inconclusive by the plan's rule.
- Reading: Situation = raw scaled_rise value > 0 (a 5-day rise) with forecast > 0 (long), falling back to the in-window 5-day price return sign where the raw value is not recorded; the coin's mean 5-bar return is the mean of its non-overlapping grid returns (positions 0,5,10,... of each window) over all its windows; the grid is not filtered by regime beyond forecast > 0; 'cases on the same date pooled' is read as a date-clustered standard error of the OLS slope (per-date sums of centred-forecast x residual, with G/(G-1) correction); the plan's 'fewer than 100 grid cases' minimum is reported as not observable.
- Size: unusual move -0.10 % (t -0.26, the cases of one day together: 764 days) per case over 5 bars, -0.014 of the coin's usual move (11.38 %); normal drift in its direction +0.70 %, total +0.60 %; 1831 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.467 (not below 1), 342 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/038-01_calm-swing-scaled-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/038-01_calm-swing-scaled-rise-continues_1d`
Measure: `measure.py`
