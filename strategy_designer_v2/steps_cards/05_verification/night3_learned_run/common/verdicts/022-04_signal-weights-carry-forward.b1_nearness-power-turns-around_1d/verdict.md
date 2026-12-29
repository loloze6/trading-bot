---
plan: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d
idea: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of (forecast/10) x (5-bar return minus coin mean 5-bar return): 0.00309787; ordinary t of the mean: 1.94082 (threshold: confirm t >= 2, reject t <= -2, with at least 300 non-zero cases)
- Supporting check: none
- Counts: non-overlapping cases where the forecast is not zero: 5528, non-overlapping cells: 5528
- Decided by: Inconclusive rule met: -2 < t < 2 with at least 300 non-zero cases.
- Reading: The mean and its t are taken over all non-overlapping 5-bar cells (zero-forecast cells contribute zero), with the coin's mean 5-bar return taken on the same grid over all its windows, while the 300 minimum counts only cells with a non-zero forecast.
- Size: unusual move -0.12 % (t -0.45, the cases of one day together: 1309 days) per case over 5 bars, -0.007 of the coin's usual move (11.13 %); normal drift in its direction +0.01 %, total -0.11 %; 2667 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.941 (not below 1), 5528 cases (30 needed)
Plan: `steps_cards/03_test_plan/night3_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d.md`
Record: `steps_cards/04_backtest/night3_learned_run/common/backtests/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around_1d`
Measure: `measure.py`
