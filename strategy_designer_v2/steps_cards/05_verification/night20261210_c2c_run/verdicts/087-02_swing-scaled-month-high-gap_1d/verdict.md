---
plan: 087-02_swing-scaled-month-high-gap_1d
idea: 087-02_swing-scaled-month-high-gap
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2513 of 2513; 90 % needed).
Evidence:
- Main measure: Welch t of excess 3-day return, nearest-to-high forecast tercile minus farthest: -0.0146031; Welch t: -2.01929 (threshold: confirm t <= -2 with mean gain > 0; reject t >= +2; else inconclusive; at least 30 grid cases per tercile (90 in all))
- Supporting check: mean gain (forecast/10) x excess 3-day return > 0: -0.00270696, passed: False
- Counts: grid cases in all: 818, grid cases in nearest tercile: 272, grid cases in farthest tercile: 272
- Decided by: The main t is <= -2 but the mean gain is <= 0.
- Reading: Situation rebuilt from the raw gap standardised over its last 60 recorded values (bar t left out, at least 20, else any gap <= 0 counts); terciles are the pooled cases sorted by forecast (stable sort) split into thirds of floor(n/3), the coin's mean 3-day return is taken on the 0,3,6,... grid of all its windows, and too few cases are reported as not observable.
- Size: unusual move +0.21 % (t 0.41, the cases of one day together: 281 days) per case over 3 bars, 0.013 of the coin's usual move (8.96 %); normal drift in its direction -0.35 %, total -0.14 %; 467 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.019 (not below 1), 272 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/087-02_swing-scaled-month-high-gap_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/087-02_swing-scaled-month-high-gap_1d`
Measure: `measure.py`
