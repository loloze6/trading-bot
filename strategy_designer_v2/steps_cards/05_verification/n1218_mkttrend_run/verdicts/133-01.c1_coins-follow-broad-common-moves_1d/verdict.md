---
plan: 133-01.c1_coins-follow-broad-common-moves_1d
idea: 133-01.c1_coins-follow-broad-common-moves
fit: exact
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of the slope of the 5-bar excess return on the forecast, cases summed per day: -0.000151104; day-clustered slope t: -0.470858 (threshold: t >= 2 confirms (with the supporting check), t <= -2 rejects)
- Supporting check: top third by |forecast|: mean sign(forecast) x (return - drift) > 0: -0.00335624, passed: False
- Counts: cases: 6021, distinct days: 753
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.471 (below 1), 6021 cases (30 needed).
- Reading: Breadth is recomputed from the closes of the coin and its 11 other coins (log-return sign, mean over the last 3 bars of the window) and the expected side is the sign of the market move's raw value; cases are grid bars 0,5,10,... of each window with a non-zero forecast and a full 5-bar return; the drift is the coin's mean 5-bar grid return over all its windows; the slope's t uses OLS with intercept and a day-clustered standard error (each day's x*residual summed into one observation, factor G/(G-1)); the top third is the ceil(n/3) cases with the largest |forecast|.
- Size: unusual move -0.00 % (t -0.01, the cases of one day together: 719 days) per case over 5 bars, -0.003 of the coin's usual move (12.08 %); normal drift in its direction +0.04 %, total +0.04 %; 5814 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.471 (below 1), 6021 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1_coins-follow-broad-common-moves_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1_coins-follow-broad-common-moves_1d`
Measure: `measure.py`
