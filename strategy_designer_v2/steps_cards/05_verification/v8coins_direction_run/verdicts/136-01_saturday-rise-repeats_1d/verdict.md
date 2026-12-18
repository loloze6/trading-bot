---
plan: 136-01_saturday-rise-repeats_1d
idea: 136-01_saturday-rise-repeats
fit: exact
status: inconclusive
---
Situation check: 96 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of position x (Saturday return - coin's mean daily return) on Friday bars: 0.000229301; t of the mean, Fridays' cases summed per day: 1.42689 (threshold: confirm: mean > 0 with t >= 2.0 (and supporting slope > 0 with t >= 2.0); reject: mean < 0 with t <= -2.0)
- Supporting check: slope of (Saturday return - 12-coin mean Saturday return) on Friday forecast: 1.26995e-05, passed: False
- Counts: distinct Fridays: 552, coin-Friday cases: 3977
- Decided by: The main measure's t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule.
- Reading: Friday bars are those whose next bar (one day later) is a Saturday; the idea's side is the sign of the mean of the eight raw scaled Saturday returns; the cross-coin mean uses every coin with a Saturday return that day; the supporting slope uses the main measure's cases with an ordinary OLS t.
- Size: unusual move +0.13 % (t 0.89, the cases of one day together: 503 days) per case over 1 bars, 0.032 of the coin's usual move (5.32 %); normal drift in its direction +0.06 %, total +0.19 %; 2185 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.427 (not below 1), 3977 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/136-01_saturday-rise-repeats_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/136-01_saturday-rise-repeats_1d`
Measure: `measure.py`
