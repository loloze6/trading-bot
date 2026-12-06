---
plan: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift_1d
idea: 103-01.g2.d1.e1_calm-chop-widening-two-day-lift
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1208 of 1208; 90 % needed).
Evidence:
- Main measure: OLS slope of 2-bar excess return (vs coin's mean 2-bar return) on forecast, in-regime grid cells: 0.000404643; OLS slope t: 1.52899 (threshold: confirm if slope t >= 2 and supporting difference > 0; reject if slope t <= -2; otherwise inconclusive)
- Supporting check: mean excess return of cells with forecast > 0 minus cells with forecast 0: 0.00480625, passed: True
- Counts: in-regime grid cells: 1159, in-regime grid cells with forecast > 0: 603, in-regime grid cells with forecast 0: 556
- Decided by: The slope's t is between -2 and 2.
- Reading: All coins in the record are used (not only the plan's instrument list), the grid is positions 0,2,4,... of each window with 'holding' the coin's mean 2-bar return on that grid over all its windows (all regimes), and the plan's minimum-count shortfalls are reported as 'not observable' as the workflow requires.
- Size: unusual move +1.17 % (t 2.93, the cases of one day together: 318 days) per case over 2 bars, 0.169 of the coin's usual move (7.02 %); normal drift in its direction +0.18 %, total +1.35 %; 404 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.529 (not below 1), 556 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1_calm-chop-widening-two-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e1_calm-chop-widening-two-day-lift_1d`
Measure: `measure.py`
