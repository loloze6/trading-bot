---
plan: 034-01.b1_agitated-downtrend-rally-fade_1d
idea: 034-01.b1_agitated-downtrend-rally-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: size-weighted excess decline |forecast| x -(r3 - coin's mean 3-bar return): -0.0123001; t of the mean, cases of one day summed: -0.118323 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of -(r3 - drift) on |forecast|: -7.21179e-05, passed: False
- Counts: cases: 448, distinct days: 178
- Decided by: The main measure's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.118 (below 1), 448 cases (30 needed).
- Reading: The main measure's mean is the plain mean over cases while its t is the ordinary t of the per-day sums of case values; cases are grid bars (positions 0,3,6,... of each window) read as falling and agitated in the record with forecast < 0 and a full 3-bar return inside the window; the drift is each coin's mean non-overlapping 3-bar return on the same grids over all its windows; the plan's 'fewer is inconclusive' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move -0.71 % (t -1.47, the cases of one day together: 327 days) per case over 3 bars, -0.086 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -1.06 %; 665 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.118 (below 1), 448 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/034-01.b1_agitated-downtrend-rally-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/034-01.b1_agitated-downtrend-rally-fade_1d`
Measure: `measure.py`
