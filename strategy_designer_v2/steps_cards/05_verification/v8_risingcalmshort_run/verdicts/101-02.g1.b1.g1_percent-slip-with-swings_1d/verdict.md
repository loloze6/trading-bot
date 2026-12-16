---
plan: 101-02.g1.b1.g1_percent-slip-with-swings_1d
idea: 101-02.g1.b1.g1_percent-slip-with-swings
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2479 of 2479; 90 % needed).
Evidence:
- Main measure: day-clustered t of the slope of excess 10-bar forward return on |forecast|: -1.0169; OLS slope t, day-clustered: -1.0169 (threshold: confirm if t <= -2 and top-third mean excess < 0; reject if t >= +2; else inconclusive)
- Supporting check: mean excess 10-bar return of the top third by |forecast|: -0.0100189, passed: True
- Counts: grid cases: 235, distinct days: 116
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule).
- Reading: Situation checked as close below its 20-bar closing high (raw component value non-zero, prices as fallback) on the short side; the coin's mean 10-bar return is taken over the non-overlapping grid of all its windows; 'same day pooled' is read as standard errors clustered by UTC day (CR1 factor G/(G-1)); the top third is the ceil(n/3) cases with the largest |forecast|; fewer than the plan's minimum counts gives 'not observable'.
- Size: unusual move -0.79 % (t -0.64, the cases of one day together: 201 days) per case over 10 bars, -0.038 of the coin's usual move (16.48 %); normal drift in its direction -1.33 %, total -2.12 %; 270 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.017 (not below 1), 235 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/101-02.g1.b1.g1_percent-slip-with-swings_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/101-02.g1.b1.g1_percent-slip-with-swings_1d`
Measure: `measure.py`
