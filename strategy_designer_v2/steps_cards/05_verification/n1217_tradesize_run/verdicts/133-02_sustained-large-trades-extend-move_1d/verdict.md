---
plan: 133-02_sustained-large-trades-extend-move_1d
idea: 133-02_sustained-large-trades-extend-move
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean signed 5-day return minus the coin's normal drift (non-overlapping grid, before costs): -0.00204766; t of the mean, cases of one day summed: -0.443968 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of signed excess return on |forecast|: 0.000982004, passed: True
- Counts: cases: 889, distinct days: 430
- Decided by: The main t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.444 (below 1), 889 cases (30 needed).
- Reading: The situation is a non-zero recorded raw component value and the expected side is the sign of the close-to-close 3-bar return inside the window (active bars in a window's first 3 bars are left out of the check); the drift is the coin's mean 5-bar return on the same per-window grid over all its windows; the t sums each day's deviations into one piece of evidence; the slope is an OLS slope of the signed excess on |forecast| over the cases; the plan's minimum of 100 cases on 50 days gives 'not observable' when not met.
- Size: unusual move -0.49 % (t -1.57, the cases of one day together: 1202 days) per case over 5 bars, -0.033 of the coin's usual move (12.59 %); normal drift in its direction +0.00 %, total -0.49 %; 1711 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.444 (below 1), 889 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02_sustained-large-trades-extend-move_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02_sustained-large-trades-extend-move_1d`
Measure: `measure.py`
