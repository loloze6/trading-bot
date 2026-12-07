---
plan: 064-01.b1_volume-shrink-rises-more-coins_1d
idea: 064-01.b1_volume-shrink-rises-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (4190 of 4190; 90 % needed).
Evidence:
- Main measure: mean of (forecast/10) x (5-day return minus the coin's normal 5-day drift), in-regime grid cases: -0.00629409; t of the mean, cases of one day summed: -0.780921 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: in-regime grid cases: 817, distinct days: 349
- Decided by: Inconclusive rule: t lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction -0.781 (below 1), 817 cases (30 needed).
- Reading: Every in-regime bar of each window's 5-bar grid (positions 0,5,10,... with a close 5 bars later in the same window) is a case, flat forecasts included; the normal drift is the coin's mean 5-bar grid return over all its windows; t is the mean over a day-clustered standard error (deviations summed per UTC day, G/(G-1) correction); the minimums are read as at least 100 cases and at least 50 distinct days, either one short making it not observable.
- Size: unusual move +0.16 % (t 0.20, the cases of one day together: 331 days) per case over 5 bars, 0.027 of the coin's usual move (11.90 %); normal drift in its direction +0.11 %, total +0.28 %; 418 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.781 (below 1), 817 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/064-01.b1_volume-shrink-rises-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/064-01.b1_volume-shrink-rises-more-coins_1d`
Measure: `measure.py`
