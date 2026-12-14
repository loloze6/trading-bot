---
plan: 087-03_down-day-near-month-high_1d
idea: 087-03_down-day-near-month-high
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1287 of 1287; 90 % needed).
Evidence:
- Main measure: OLS slope of drift-adjusted 3-bar forward return on |forecast| (short bars, non-overlapping grid): -0.000614118; slope t (day-clustered): -0.574457 (threshold: confirm: slope < 0 with t <= -2 and supporting check passes; reject: slope > 0 with t >= +2; else inconclusive)
- Supporting check: mean drift-adjusted 3-bar return in the short's direction > 0: -0.00904783, passed: False
- Counts: independent cases: 388, days: 169
- Decided by: Inconclusive: the slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.574 (below 1), 388 cases (30 needed).
- Reading: Situation bars are bars closing below their open with the near_high proximity recorded, on the short side (regime left to code); the coin's normal drift is its mean 3-bar return on the non-overlapping grids of all its windows; 'cases of one day taken together' is read as a day-clustered (CR1) standard error for the slope; independent cases are short-forecast grid bars with a 3-bar forward return inside the window, and days are their distinct UTC dates.
- Size: unusual move -0.42 % (t -0.78, the cases of one day together: 320 days) per case over 3 bars, -0.055 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -0.78 %; 604 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.574 (below 1), 388 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/087-03_down-day-near-month-high_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/087-03_down-day-near-month-high_1d`
Measure: `measure.py`
