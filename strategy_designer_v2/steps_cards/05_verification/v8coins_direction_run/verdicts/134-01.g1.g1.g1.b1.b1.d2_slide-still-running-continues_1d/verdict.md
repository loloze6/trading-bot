---
plan: 134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues_1d
idea: 134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (142 of 142; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 10-bar move of short bets (forecast <= -2): 0.0490157; t of the mean, cases of a day summed: 2.73215 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases (distinct days); reject: mean < 0 with t <= -2)
- Supporting check: Spearman |forecast| vs short-side unusual move: -0.104335, passed: False
- Counts: cases: 110, distinct days: 59
- Decided by: A confirming t (>= 2, mean above 0) but the Spearman correlation is not above 0.
- Reading: The fall day is recomputed from closes as the 1-bar return of bar t-2 over the 20-bar standard deviation of 1-bar returns (accepted with the deviation ending either at t-2 or at t, active bars without enough history left out of the check); a case is a bar with forecast <= -2 whose 10-bar forward return lies inside its window, the drift is the coin's mean 10-bar return on each window's grid 0,10,20,..., the t uses deviations summed per day (clustered by day), the minimum is 30 distinct days, and the Spearman uses every case.
- Size: unusual move +5.09 % (t 2.60, the cases of one day together: 50 days) per case over 10 bars, 0.338 of the coin's usual move (16.61 %); normal drift in its direction -0.52 %, total +4.57 %; 93 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.732 (not below 1), 110 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d2_slide-still-running-continues_1d`
Measure: `measure.py`
