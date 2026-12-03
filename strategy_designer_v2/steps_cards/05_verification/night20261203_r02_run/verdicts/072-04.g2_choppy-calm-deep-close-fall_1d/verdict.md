---
plan: 072-04.g2_choppy-calm-deep-close-fall_1d
idea: 072-04.g2_choppy-calm-deep-close-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2145 of 2145; 90 % needed).
Evidence:
- Main measure: slope of 3-day excess return (minus normal drift) on depth forecast, choppy calm bars: 0.000241444; t of OLS slope, day-clustered: 0.417625 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; at least 100 cases on at least 60 days)
- Supporting check: book Sharpe minus holding Sharpe on regime days: -0.0280856, passed: False
- Counts: non-overlapping regime cases: 832, distinct days: 414
- Decided by: |t| < 2 for the slope: inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.418 (below 1), 832 cases (30 needed).
- Reading: Situation = raw depth (last_history_value, recomputed from closes where missing) below 0 with a short forecast; cases = choppy/calm bars on each window's 0,3,6,... grid with a 3-bar forward return and a recorded post_pipeline_value; normal drift = coin's mean non-overlapping 3-bar return over all its windows; t = OLS slope with day-clustered (summed per day) standard error, G/(G-1) corrected; book regime-day return = postRebalance_total_value next close / this close - 1, holding = close-to-close, averaged over coins in regime per date; plan's 'fewer cases -> inconclusive' applied as 'not observable'.
- Size: unusual move -0.29 % (t -0.62, the cases of one day together: 335 days) per case over 3 bars, -0.026 of the coin's usual move (8.16 %); normal drift in its direction -0.22 %, total -0.51 %; 511 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.418 (below 1), 832 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/072-04.g2_choppy-calm-deep-close-fall_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/072-04.g2_choppy-calm-deep-close-fall_1d`
Measure: `measure.py`
