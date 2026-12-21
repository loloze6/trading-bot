---
plan: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d
idea: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (210 of 210; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted short-side drift-adjusted 10-bar return of slide cases: 0.0532817; t of the weighted mean, cases of one day as one: 3.56235 (threshold: t >= 2 confirms (with supporting difference < 0); t <= -2 rejects; at least 30 slide cases)
- Supporting check: mean drift-adjusted 10-bar return, slide (raw<0) minus rebound (raw>=0) regime bars: -0.0202449, passed: True
- Counts: slide cases: 170, days of slide cases: 71, supporting slide cases: 170, supporting rebound cases: 162
- Decided by: The weighted short-side unusual move has a t of 2 or more and the slide-minus-rebound difference is below 0.
- Reading: Sharp fall recomputed per window as the 1-day close return two bars back over the rolling 20-bar std (ddof 1) of daily returns, active bars without that history left out of the agreement; cases are counted once per 10-bar grid cell of each window (the first qualifying bar of the cell), drift is the coin's mean 10-bar return on that grid over all its windows, the t clusters cases by UTC day, the supporting check's regime bars are the bars where the slide component is recorded, and the plan's 'fewer than 30 slide cases' is applied as the minimum count.
- Size: unusual move +4.99 % (t 3.40, the cases of one day together: 64 days) per case over 10 bars, 0.328 of the coin's usual move (16.68 %); normal drift in its direction -0.72 %, total +4.27 %; 152 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d`
Measure: `measure.py`
