---
plan: 031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal_1d
idea: 031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess gain of position x (next-day return - XMR mean daily return): 0.000114228; t of the mean: 1.22912 (threshold: t >= 2 (with the supporting check) confirms, t <= -2 rejects, otherwise inconclusive)
- Supporting check: fall-side slope larger in size than rise-side slope, both negative (|fall| - |rise|): 0.00127067, passed: False
- Counts: bars with a non-zero position: 54941, bars in the main measure: 55178, bars with z < 0: 27715, bars with z > 0: 27370
- Decided by: The mean excess gain's t (1.23) lies between -2 and 2.
- Reading: Every bar with a non-zero volatility-scaled return z (fade_move's raw value) is a bar of the situation, on the side opposite to z's sign; the excess gain is taken on every bar with a next-day return in its window, the coin's mean daily return is the mean of all next-day returns over all windows, the minimum count is of bars with a non-zero postRebalance_current_allocation, and the slopes are ordinary least-squares slopes of next-day return on raw z.
- Size: unusual move +0.05 % (t 0.63, the cases of one day together: 3750 days) per case over 1 bars, 0.010 of the coin's usual move (5.44 %); normal drift in its direction +0.01 %, total +0.06 %; 32757 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.229 (not below 1), 27370 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_longreversal_run/plans/031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal_1d.md`
Record: `steps_cards/04_backtest/night6_longreversal_run/common/backtests/031-03.g1.b1.d2.e2.g1_xmr-next-day-move-reversal_1d`
Measure: `measure.py`
