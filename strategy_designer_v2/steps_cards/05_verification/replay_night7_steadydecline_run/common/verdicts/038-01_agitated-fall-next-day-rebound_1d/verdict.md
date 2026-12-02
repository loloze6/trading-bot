---
plan: 038-01_agitated-fall-next-day-rebound_1d
idea: 038-01_agitated-fall-next-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (day-clustered t): 0.000211399; day-clustered t of the slope: 0.709331 (threshold: confirm: slope > 0 with t >= 2 (and weighted mean excess > 0); reject: slope < 0 with t <= -2)
- Supporting check: forecast-weighted mean next-day excess return: 0.00302988, passed: True
- Counts: cases: 2080, distinct days: 727
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.709 (below 1), 2080 cases (30 needed).
- Reading: Situation = a down day (raw one-day percent return < 0, recomputed from closes where the component is not recorded) with a long forecast; cases are all bars with forecast > 0 as the plan states, without a further regime filter; the slope is OLS with intercept of the next-day excess return (fraction) on the forecast, with CR1 day-clustered standard errors (G/(G-1)*(N-1)/(N-K)); the coin's mean daily return is the mean of all its in-window one-day returns.
- Size: unusual move +0.15 % (t 0.58, the cases of one day together: 524 days) per case over 1 bars, 0.031 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.22 %; 1332 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.709 (below 1), 2080 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_steadydecline_run/plans/038-01_agitated-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/common/backtests/038-01_agitated-fall-next-day-rebound_1d`
Measure: `measure.py`
