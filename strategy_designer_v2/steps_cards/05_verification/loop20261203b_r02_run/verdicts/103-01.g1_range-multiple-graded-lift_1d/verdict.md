---
plan: 103-01.g1_range-multiple-graded-lift_1d
idea: 103-01.g1_range-multiple-graded-lift
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2783 of 2783; 90 % needed).
Evidence:
- Main measure: mean 5-bar excess return, top third minus bottom third of forecast (choppy calm, grid): 0.0141666; Welch t: 1.36362 (threshold: difference > 0 with Welch t >= 2 to confirm; difference < 0 with Welch t <= -2 to reject)
- Supporting check: Spearman correlation of forecast with 5-bar excess return, all regime grid cases: 0.0633501, passed: True
- Counts: grid cases in the regime: 537, grid cases in the top third: 179, grid cases in the bottom third: 179
- Decided by: Welch t between -2 and 2 (or undefined), meeting neither confirm nor reject (inconclusive rule).
- Reading: Terciles are taken by rank over the pooled regime grid cases with a forward return (sorted by forecast, ties broken by coin, window and time; bottom and top floor(n/3) cases), and the coin's mean 5-bar return is taken on the non-overlapping grid of all its windows' bars.
- Size: unusual move -0.32 % (t -0.60, the cases of one day together: 399 days) per case over 5 bars, -0.036 of the coin's usual move (11.34 %); normal drift in its direction +0.53 %, total +0.21 %; 576 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.364 (not below 1), 179 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g1_range-multiple-graded-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1_range-multiple-graded-lift_1d`
Measure: `measure.py`
