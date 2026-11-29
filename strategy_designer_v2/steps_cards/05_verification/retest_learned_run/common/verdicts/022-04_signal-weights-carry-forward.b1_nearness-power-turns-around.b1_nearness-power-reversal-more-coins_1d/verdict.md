---
plan: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d
idea: 022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of forecast/10 x (5-bar forward return minus coin's mean 5-bar return), before costs: 0.00357652; t of the mean: 1.89543 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 300 non-zero-forecast cases)
- Supporting check: none
- Counts: cases with a non-zero forecast: 3487, grid cases: 3487
- Decided by: The t is strictly between -2 and 2 (or the mean and t disagree in sign), meeting neither confirm nor reject.
- Reading: The mean and t are taken over all grid cases at positions 0, 5, 10, ... of each window with a full 5-bar forward return (zero-forecast cases contribute 0), the coin's mean 5-bar return is the mean of its grid returns over all its windows, and the 300-case minimum counts the non-zero-forecast cases.
- Size: unusual move +0.00 % (t 0.02, the cases of one day together: 984 days) per case over 5 bars, 0.014 of the coin's usual move (9.71 %); normal drift in its direction +0.03 %, total +0.03 %; 1723 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.895 (not below 1), 3487 cases (30 needed)
Plan: `steps_cards/03_test_plan/retest_learned_run/plans/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d.md`
Record: `steps_cards/04_backtest/retest_learned_run/common/backtests/022-04_signal-weights-carry-forward.b1_nearness-power-turns-around.b1_nearness-power-reversal-more-coins_1d`
Measure: `measure.py`
