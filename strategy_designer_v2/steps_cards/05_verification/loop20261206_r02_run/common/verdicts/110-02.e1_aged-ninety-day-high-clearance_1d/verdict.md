---
plan: 110-02.e1_aged-ninety-day-high-clearance_1d
idea: 110-02.e1_aged-ninety-day-high-clearance
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (539 of 539; 90 % needed).
Evidence:
- Main measure: mean excess 20-bar forward return of cases over holding the coin: 0.118719; t of the mean, cases of one day pooled: 2.67593 (threshold: confirm: mean > 0 with day-pooled t >= 2 and age difference > 0; reject: t <= -2 or age-difference Welch t <= -2)
- Supporting check: mean excess return, older-than-median peak age minus at/below median: 0.0416589, passed: True
- Counts: cases: 116, distinct days: 102
- Decided by: Confirm rule met: mean excess return > 0 with t >= 2 and older-minus-younger difference > 0.
- Reading: Situation = bars with recorded peak_age >= 1 (recomputed from closes where not recorded), side long; cases are long-side band rises of the forecast, first per 20-bar grid cell of each window, kept only on bars the record's regime columns read rising and calm and with close[t+20] in the window; the day-pooled t uses per-day summed deviations with a D/(D-1) correction; the plan's minimum of 30 cases and 30 days is applied as 'not observable'.
- Size: unusual move +11.87 % (t 2.69, the cases of one day together: 102 days) per case over 20 bars, 0.373 of the coin's usual move (23.63 %); normal drift in its direction +3.23 %, total +15.10 %; 116 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/110-02.e1_aged-ninety-day-high-clearance_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/110-02.e1_aged-ninety-day-high-clearance_1d`
Measure: `measure.py`
