---
plan: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d
idea: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted short-side drift-adjusted 10-bar return of slide cases: 0.0463541; t of the weighted mean, cases of one day as one: 2.66062 (threshold: t >= 2 confirms (with supporting difference < 0); t <= -2 rejects; at least 30 slide cases)
- Supporting check: mean drift-adjusted 10-bar return, slide (raw<0) minus rebound (raw>=0) regime bars: -0.00885561, passed: True
- Counts: slide cases: 94, days of slide cases: 50, supporting slide cases: 94, supporting rebound cases: 90
- Decided by: The weighted short-side unusual move has a t of 2 or more and the slide-minus-rebound difference is below 0.
- Reading: Sharp fall recomputed per window as the 1-day close return two bars back over the rolling 20-bar std (ddof 1) of daily returns, active bars without that history left out of the agreement; cases are counted once per 10-bar grid cell of each window (the first qualifying bar of the cell), drift is the coin's mean 10-bar return on that grid over all its windows, the t clusters cases by UTC day, the supporting check's regime bars are the bars where the slide component is recorded, and the plan's 'fewer than 30 slide cases' is applied as the minimum count.
- Size: unusual move +4.48 % (t 2.49, the cases of one day together: 48 days) per case over 10 bars, 0.300 of the coin's usual move (16.61 %); normal drift in its direction -0.57 %, total +3.91 %; 85 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (38 cases, 38 days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1_falling-calm-weak-rebound-slide_1d`
Measure: `measure.py`
