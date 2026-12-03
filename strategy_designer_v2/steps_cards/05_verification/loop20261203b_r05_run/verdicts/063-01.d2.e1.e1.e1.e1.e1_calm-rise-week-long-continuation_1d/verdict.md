---
plan: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation_1d
idea: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1649 of 1649; 90 % needed).
Evidence:
- Main measure: slope of next-10-bar unusual return on forecast, rising calm grid bars: 0.00105696; day-clustered OLS slope t: 0.557335 (threshold: slope t >= 2 confirms (with supporting check); slope t <= -2 rejects)
- Supporting check: mean unusual 10-bar move on grid bars with forecast > 0: 0.0056866, passed: True
- Counts: rising calm grid cases: 287, grid cases with forecast > 0: 156, distinct days of forecast > 0 cases: 88
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.557 (below 1), 88 cases (30 needed).
- Reading: Grid = positions 0,10,20,... of each window, kept when regime_trend is rising and regime_agitation is calm and the 10-bar return stays inside the window; drift = coin's mean non-overlapping 10-bar return over all its windows (all regimes); slope t from pooled OLS with day-clustered (summed per day) standard errors with G/(G-1)*(N-1)/(N-K) correction; the plan's 'fewer cases is inconclusive' is reported as 'not observable' per the workflow.
- Size: unusual move +0.20 % (t 0.18, the cases of one day together: 200 days) per case over 10 bars, -0.030 of the coin's usual move (14.09 %); normal drift in its direction +1.63 %, total +1.83 %; 277 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.557 (below 1), 88 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation_1d`
Measure: `measure.py`
