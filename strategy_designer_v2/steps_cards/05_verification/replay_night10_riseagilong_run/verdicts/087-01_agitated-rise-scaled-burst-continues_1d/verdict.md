---
plan: 087-01_agitated-rise-scaled-burst-continues_1d
idea: 087-01_agitated-rise-scaled-burst-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (321 of 321; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar forward return over holding the coin, on forecast > 0 grid cases: 0.0145856; t of the mean, cases pooled by day: 1.09375 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of excess 3-bar return on forecast: -0.00695665, passed: False
- Counts: independent case-days: 78, cases: 104
- Decided by: The day-pooled t lies between -2 and 2: any other result is inconclusive.
- Reading: Situation taken as the push component's raw value (3-day return over 30-day std x sqrt 3) >= 1.1547 on the long side, read from last_history_value and recomputed from closes only where not recorded; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; the day-pooled t sums the cases' deviations per UTC day with a G/(G-1) correction; the plan's 30 case-days minimum is applied as 'not observable'.
- Size: unusual move +0.93 % (t 0.97, the cases of one day together: 143 days) per case over 3 bars, 0.118 of the coin's usual move (8.71 %); normal drift in its direction +0.42 %, total +1.36 %; 172 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.094 (not below 1), 78 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night10_riseagilong_run/plans/087-01_agitated-rise-scaled-burst-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night10_riseagilong_run/backtests/087-01_agitated-rise-scaled-burst-continues_1d`
Measure: `measure.py`
