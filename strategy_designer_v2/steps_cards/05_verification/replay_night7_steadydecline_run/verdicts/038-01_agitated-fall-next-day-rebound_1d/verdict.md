---
plan: 038-01_agitated-fall-next-day-rebound_1d
idea: 038-01_agitated-fall-next-day-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (day-clustered t): 0.000451296; day-clustered t of the slope: 1.38713 (threshold: confirm: slope > 0 with t >= 2 (and weighted mean excess > 0); reject: slope < 0 with t <= -2)
- Supporting check: forecast-weighted mean next-day excess return: 0.00696842, passed: True
- Counts: cases: 778, distinct days: 471
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation = a down day (raw one-day percent return < 0, recomputed from closes where the component is not recorded) with a long forecast; cases are all bars with forecast > 0 as the plan states, without a further regime filter; the slope is OLS with intercept of the next-day excess return (fraction) on the forecast, with CR1 day-clustered standard errors (G/(G-1)*(N-1)/(N-K)); the coin's mean daily return is the mean of all its in-window one-day returns.
- Size: unusual move +0.47 % (t 1.75, the cases of one day together: 318 days) per case over 1 bars, 0.106 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.59 %; 493 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.387 (not below 1), 778 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_steadydecline_run/plans/038-01_agitated-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/backtests/038-01_agitated-fall-next-day-rebound_1d`
Measure: `measure.py`
