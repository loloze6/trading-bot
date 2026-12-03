---
plan: 031-02.b1.d2_rebound-graded-by-turbulence_1d
idea: 031-02.b1.d2_rebound-graded-by-turbulence
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 2-bar return on forecast, grid bars with forecast > 0: 0.000274321; slope t, day-clustered: 1.42702 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2)
- Supporting check: mean excess 2-bar return on forecast > 0 grid bars: 0.00046251, passed: True
- Counts: grid bars with forecast > 0: 13382, distinct days: 1672
- Decided by: Inconclusive: the slope's t is between -2 and 2.
- Reading: Situation = bars whose raw component value (or its recomputation from prices when missing) is > 0 on a down close, long side; grid = rows 0,2,4,... of each window; the coin's mean 2-bar return is the mean over all its windows' grid returns; the slope's t uses a day-clustered standard error (per-day sums of the score, factor G/(G-1)); the plan's minimum counts, when not reached, give 'not observable'.
- Size: unusual move -0.02 % (t -0.15, the cases of one day together: 2602 days) per case over 2 bars, -0.003 of the coin's usual move (7.53 %); normal drift in its direction +0.26 %, total +0.23 %; 15948 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.427 (not below 1), 1672 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_streak_run/plans/031-02.b1.d2_rebound-graded-by-turbulence_1d.md`
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-02.b1.d2_rebound-graded-by-turbulence_1d`
Measure: `measure.py`
