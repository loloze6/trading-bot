---
plan: 130-02_aged-calm-uptrend-gives-back_1d
idea: 130-02_aged-calm-uptrend-gives-back
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2157 of 2157; 90 % needed).
Evidence:
- Main measure: slope of 20-bar excess return on calm-uptrend age (day-clustered t): -0.000370746; OLS slope t, clustered by day: -0.455701 (threshold: confirm: slope t <= -2 with oldest third's mean excess < 0; reject: slope t >= +2)
- Supporting check: mean excess 20-bar return of the oldest third of cases (by age) below 0: 0.0331113, passed: False
- Counts: independent cases: 102, distinct days: 51
- Decided by: Inconclusive: the slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction +0.456 (below 1), 102 cases (30 needed).
- Reading: The situation is a bar whose calm_uptrend_age raw value is above 0 with a negative forecast; the coin's mean 20-bar return is the mean over the non-overlapping 20-bar grid (positions 0, 20, 40, ... of each window, all bars) of all its windows; the slope's t clusters residuals by UTC calendar day with the usual small-sample correction; the oldest third is the ceil(n/3) cases with the largest age (ties broken by time); the minimum of 30 cases and 30 days is applied as 'not observable'.
- Size: unusual move +2.90 % (t 1.18, the cases of one day together: 50 days) per case over 20 bars, 0.143 of the coin's usual move (21.84 %); normal drift in its direction -3.76 %, total -0.86 %; 63 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.456 (below 1), 102 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/130-02_aged-calm-uptrend-gives-back_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/130-02_aged-calm-uptrend-gives-back_1d`
Measure: `measure.py`
