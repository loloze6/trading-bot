---
plan: 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d
idea: 025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move, mean_reversion cases minus trending cases: -0.0141333; Welch t: -4.2978 (threshold: confirm at Welch t <= -2 with the supporting check passing; reject at Welch t >= +2)
- Supporting check: same difference on cases with rise reading above pooled median, more negative than main: -0.0210743, passed: True
- Counts: mean_reversion cases: 3591, trending cases: 3417, mean_reversion cases above median rise: 1682, trending cases above median rise: 1822
- Decided by: Welch t <= -2 on the main difference and the above-median difference is more negative.
- Reading: The unusual move is the raw 5-bar return minus the coin's mean 5-bar grid return, not signed by the bet's direction (the plan compares returns across regimes), the case's regime is the bar's recorded regime, the first bet of each 5-bar grid cell is the case, and the plan's 30-case minimum per regime is applied as 'not observable'.
- Size: unusual move +0.70 % (t 2.48, the cases of one day together: 1762 days) per case over 5 bars, 0.053 of the coin's usual move (12.26 %); normal drift in its direction +0.05 %, total +0.76 %; 7008 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night4_fallingbounce_run/plans/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d.md`
Record: `steps_cards/04_backtest/night4_fallingbounce_run/common/backtests/025-03_bounce-falling-versus-rising-regime.b1_falling-regime-bounce-all-coins_1d`
Measure: `measure.py`
