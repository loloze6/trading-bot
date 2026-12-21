---
plan: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d
idea: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side 10-bar excess return: 0.0253019; t of the weighted mean, cases summed per day: 1.97417 (threshold: confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman of |forecast| vs short-side excess: 0.0138965, passed: True
- Counts: cases: 158, distinct days: 86
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The situation is checked on active bars where the lagged fall (1-bar return two bars back over the 20-bar std of daily returns, recomputed from closes inside the window) and the slide (recorded raw value, else the 2-bar return) exist, every bar with forecast below 0 is a case (no grid, as the plan says 'each case'), the coin's mean 10-bar return is taken on the non-overlapping grid of all its windows, the weighted mean's t clusters the weighted deviations by UTC day, and the plan's 'fewer cases' minimum is reported as not observable.
- Size: unusual move +3.09 % (t 2.09, the cases of one day together: 70 days) per case over 10 bars, 0.207 of the coin's usual move (16.61 %); normal drift in its direction -0.69 %, total +2.40 %; 119 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.974 (not below 1), 158 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1_calm-sharp-fall-slide-continues_1d`
Measure: `measure.py`
