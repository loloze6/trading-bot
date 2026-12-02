---
plan: 087-01_agitated-rise-scaled-burst-continues_1d
idea: 087-01_agitated-rise-scaled-burst-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (721 of 721; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar forward return over holding the coin, on forecast > 0 grid cases: 0.00729452; t of the mean, cases pooled by day: 0.680056 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of excess 3-bar return on forecast: -0.00182094, passed: False
- Counts: independent case-days: 136, cases: 246
- Decided by: The day-pooled t lies between -2 and 2: any other result is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.680 (below 1), 136 cases (30 needed).
- Reading: Situation taken as the push component's raw value (3-day return over 30-day std x sqrt 3) >= 1.1547 on the long side, read from last_history_value and recomputed from closes only where not recorded; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; the day-pooled t sums the cases' deviations per UTC day with a G/(G-1) correction; the plan's 30 case-days minimum is applied as 'not observable'.
- Size: unusual move +0.32 % (t 0.48, the cases of one day together: 247 days) per case over 3 bars, 0.044 of the coin's usual move (8.33 %); normal drift in its direction +0.40 %, total +0.72 %; 378 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.680 (below 1), 136 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night10_riseagilong_run/plans/087-01_agitated-rise-scaled-burst-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night10_riseagilong_run/common/backtests/087-01_agitated-rise-scaled-burst-continues_1d`
Measure: `measure.py`
