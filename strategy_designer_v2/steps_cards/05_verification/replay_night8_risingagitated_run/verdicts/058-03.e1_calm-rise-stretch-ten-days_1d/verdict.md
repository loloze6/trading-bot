---
plan: 058-03.e1_calm-rise-stretch-ten-days_1d
idea: 058-03.e1_calm-rise-stretch-ten-days
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1277 of 1277; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar forward excess return on raw dist20, in-profile grid bars, pooled: 0.00442168; OLS slope t: 3.09221 (threshold: slope t >= 2 (with supporting mean excess > 0) confirms; t <= -2 rejects; fewer than 30 in-profile grid cases)
- Supporting check: mean 10-bar excess return on grid bars with forecast > 0: 0.0219232, passed: True
- Counts: in-profile grid cases: 222, supporting grid cases (forecast > 0): 120
- Decided by: The slope's t is 2 or more and the supporting check's mean excess return is above 0.
- Reading: Situation = close above its 20-day SMA (raw dist20 > 0) with forecast > 0 (long); dist20 read from last_history_value, recomputed from the window's closes (same units) where not recorded; in-profile = regime_trend 'rising' and regime_agitation 'calm'; coin mean 10-bar return from the non-overlapping grid of all its windows; the supporting check uses all grid bars with forecast > 0; the plan's 'fewer than 30 in-profile grid cases' is treated as a minimum count (not observable).
- Size: unusual move -0.49 % (t -0.33, the cases of one day together: 139 days) per case over 10 bars, -0.049 of the coin's usual move (14.49 %); normal drift in its direction +1.27 %, total +0.78 %; 180 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: too few cases on the check folds (61 cases, None days)
Plan: `steps_cards/03_test_plan/replay_night8_risingagitated_run/plans/058-03.e1_calm-rise-stretch-ten-days_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingagitated_run/backtests/058-03.e1_calm-rise-stretch-ten-days_1d`
Measure: `measure.py`
