---
plan: 133-07_monthly-leader-rebalanced-down_1d
idea: 133-07_monthly-leader-rebalanced-down
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean gain (forecast/10) x (7-bar return minus the coin's normal 7-bar drift) on short cases: -0.00574486; t of the mean, cases of one day summed: -0.813638 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and supporting difference < 0); reject: mean < 0 with t <= -2)
- Supporting check: top third minus bottom third by |forecast| of mean excess 7-bar return: 0.00829696, passed: False
- Counts: distinct days with short cases: 478, cases across all coins: 1773
- Decided by: The t lies between -2 and 2: inconclusive by the plan's rule. No effect (common/verdicts.md): t in the idea's direction -0.814 (below 1), 478 cases (30 needed).
- Reading: Cases are grid bars 0,7,14,... of each window with forecast < 0 and a close 7 bars later in the same window; the drift is the coin's mean 7-bar return over all its grid bars in all windows; the t uses day-summed deviations with a G/(G-1) correction; thirds are cut by sorting |forecast| (stable) into three near-equal groups, excess return unsigned; the plan's minimum counts, when unmet, give 'not observable'.
- Size: unusual move -0.27 % (t -0.56, the cases of one day together: 1231 days) per case over 7 bars, -0.010 of the coin's usual move (14.54 %); normal drift in its direction -1.14 %, total -1.41 %; 1690 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.814 (below 1), 478 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-07_monthly-leader-rebalanced-down_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-07_monthly-leader-rebalanced-down_1d`
Measure: `measure.py`
