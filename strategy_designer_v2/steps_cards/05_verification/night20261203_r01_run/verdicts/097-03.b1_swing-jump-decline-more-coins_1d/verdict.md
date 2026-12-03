---
plan: 097-03.b1_swing-jump-decline-more-coins_1d
idea: 097-03.b1_swing-jump-decline-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (691 of 691; 90 % needed).
Evidence:
- Main measure: mean unusual short-side 10-bar move per case (vs coin's mean 10-bar return): 0.0217634; t of the mean, day-clustered SE: 1.74426 (threshold: confirm: mean > 0 with t >= 2 and supporting check passing; reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower |forecast| half mean unusual move: -0.00730756, passed: False
- Counts: independent days carrying cases: 178, cases: 227
- Decided by: The t of the mean unusual short-side move lies between -2 and 2.
- Reading: Situation check uses the 3-day close-to-close return recomputed from prices inside each window (active bars in a window's first 3 bars, where it cannot be computed, are left out); cases are short bets (forecast more negative by >= 2 points from its lowest short level since the last bet, reset at flat) on bars whose recorded regime is rising and agitated, the first such bet in each 10-bar grid cell from each window's first row, unusual move = -(r10 - coin mean grid 10-bar return over all windows), t with day-clustered standard error (G/(G-1) correction), and the median split puts |forecast| above the median in the upper half and at or below it in the lower half.
- Size: unusual move +2.18 % (t 1.75, the cases of one day together: 178 days) per case over 10 bars, 0.118 of the coin's usual move (15.04 %); normal drift in its direction -1.45 %, total +0.72 %; 227 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.744 (not below 1), 178 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-03.b1_swing-jump-decline-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-03.b1_swing-jump-decline-more-coins_1d`
Measure: `measure.py`
