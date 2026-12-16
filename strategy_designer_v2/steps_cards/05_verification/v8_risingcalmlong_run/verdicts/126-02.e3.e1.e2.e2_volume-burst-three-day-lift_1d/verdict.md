---
plan: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift_1d
idea: 126-02.e3.e1.e2.e2_volume-burst-three-day-lift
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (691 of 691; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean 3-bar excess return over the coin's mean 3-bar return: 0.0180856; t of the weighted mean, cases summed by day: 1.96731 (threshold: confirm: mean > 0 with t >= 2 (and supporting check passes); reject: mean < 0 with t <= -2)
- Supporting check: OLS coefficient of volume excess on 3-bar excess return, controlling for the up day's return (t >= 1, > 0): -0.37443, passed: False
- Counts: cases: 235, distinct days: 169, regression cases: 231
- Decided by: The weighted mean's t lies between -2 and 2, so heavy-volume up days do no better than ordinary ones.
- Reading: Cases are grid bars (positions 0,3,6,... per window) with forecast > 0 and a 3-bar return inside the window; the drift is the coin's mean grid 3-bar return over all its windows; the weighted mean's t uses the forecast-weighted deviations summed per UTC day (clustered SE with D/(D-1) correction); the supporting regression is ordinary OLS with an intercept on the raw volume excess and the day's return, unweighted, dropping cases with a missing value (e.g. a window's first bar); the situation is an up day with raw volume excess > 0, long, regime excluded from the check.
- Size: unusual move +0.94 % (t 1.56, the cases of one day together: 299 days) per case over 3 bars, 0.106 of the coin's usual move (8.91 %); normal drift in its direction +0.57 %, total +1.52 %; 390 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.967 (not below 1), 231 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/126-02.e3.e1.e2.e2_volume-burst-three-day-lift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/126-02.e3.e1.e2.e2_volume-burst-three-day-lift_1d`
Measure: `measure.py`
