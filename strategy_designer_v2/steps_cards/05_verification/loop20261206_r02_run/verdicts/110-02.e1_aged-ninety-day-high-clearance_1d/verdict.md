---
plan: 110-02.e1_aged-ninety-day-high-clearance_1d
idea: 110-02.e1_aged-ninety-day-high-clearance
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (352 of 352; 90 % needed).
Evidence:
- Main measure: mean excess 20-bar forward return of cases over holding the coin: 0.147163; t of the mean, cases of one day pooled: 2.2944 (threshold: confirm: mean > 0 with day-pooled t >= 2 and age difference > 0; reject: t <= -2 or age-difference Welch t <= -2)
- Supporting check: mean excess return, older-than-median peak age minus at/below median: 0.00755333, passed: True
- Counts: cases: 73, distinct days: 66
- Decided by: Confirm rule met: mean excess return > 0 with t >= 2 and older-minus-younger difference > 0.
- Reading: Situation = bars with recorded peak_age >= 1 (recomputed from closes where not recorded), side long; cases are long-side band rises of the forecast, first per 20-bar grid cell of each window, kept only on bars the record's regime columns read rising and calm and with close[t+20] in the window; the day-pooled t uses per-day summed deviations with a D/(D-1) correction; the plan's minimum of 30 cases and 30 days is applied as 'not observable'.
- Size: unusual move +14.72 % (t 2.31, the cases of one day together: 66 days) per case over 20 bars, 0.493 of the coin's usual move (26.01 %); normal drift in its direction +3.89 %, total +18.61 %; 73 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (34 cases, 31 days)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-02.e1_aged-ninety-day-high-clearance_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/110-02.e1_aged-ninety-day-high-clearance_1d`
Measure: `measure.py`
