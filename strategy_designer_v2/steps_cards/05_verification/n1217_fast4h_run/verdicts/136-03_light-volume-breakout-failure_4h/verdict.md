---
plan: 136-03_light-volume-breakout-failure_4h
idea: 136-03_light-volume-breakout-failure
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 3-bar short-direction move net of coin drift, per bet case: 0.00125128; t of the mean, cases of one day pooled: 1.87135 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of short-direction move on |forecast|: 3.90057e-05, passed: True
- Counts: cases: 5000, days: 1949
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation recomputed per window from prices (close > max high of 6 prior bars) and from light_vol's last_history_value (+1 < 1, prices where missing), active bars whose prior history is not in the window are left out of the agreement; cases are short-side bets (forecast rise of >= 2 points from its lowest level on that side since its last bet), the first one in each 3-bar grid cell of its window; days for pooling are the UTC dates of the signal bar's timestamp, with a D/(D-1) clustered standard error; size is |forecast|; fewer than 100 cases is 'not observable'.
- Size: unusual move +0.13 % (t 1.87, the cases of one day together: 1949 days) per case over 3 bars, 0.031 of the coin's usual move (3.81 %); normal drift in its direction -0.08 %, total +0.04 %; 5000 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.871 (not below 1), 5000 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/136-03_light-volume-breakout-failure_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/136-03_light-volume-breakout-failure_4h`
Measure: `measure.py`
