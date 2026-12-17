---
plan: 133-03_rank-drop-day-rebounds_1d
idea: 133-03_rank-drop-day-rebounds
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return of forecast>0 grid cases over the coin's mean 3-bar return: -0.00101052; t of the mean, cases of one day together: -0.401823 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope check passes; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess return on forecast (t >= 1, positive): -9.65497e-05, passed: False
- Counts: grid cases: 4664, distinct days: 1141
- Decided by: The t of the mean excess 3-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.402 (below 1), 4664 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a close 3 bars later in the same window; the coin's mean 3-bar return is over the same grid on all its windows; the t of the mean sums the deviations of cases of one UTC day (cluster-robust, G/(G-1) correction); the slope t is the ordinary OLS t; the plan's minimum of 100 cases over 60 days, if missed, gives 'not observable'.
- Size: unusual move -0.10 % (t -0.58, the cases of one day together: 2968 days) per case over 3 bars, -0.008 of the coin's usual move (9.00 %); normal drift in its direction +0.40 %, total +0.31 %; 7546 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.402 (below 1), 4664 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-03_rank-drop-day-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-03_rank-drop-day-rebounds_1d`
Measure: `measure.py`
