---
plan: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week_1d
idea: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1649 of 1649; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on forecast (cases forecast > 0, non-overlapping 10-bar grid): 0.00101356; t of the OLS slope, cases summed per day (day-clustered): 0.445311 (threshold: confirm: slope > 0 with t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess return, top third of cases by forecast minus bottom third: 0.0112188, passed: True
- Counts: cases with forecast above 0: 156, days the cases fall on: 88
- Decided by: The slope's t lies between -2 and 2 (or cannot be computed): inconclusive by the plan. No effect (common/verdicts.md): t in the idea's direction +0.445 (below 1), 88 cases (30 needed).
- Reading: Situation taken as raw swing_rise > 0 with a long forecast; the coin's mean 10-bar return is taken on the same non-overlapping grid of all its windows; the slope is OLS with an intercept and its t uses a day-clustered standard error (sum over days of the summed x-deviation times residual, squared, without small-sample correction); top and bottom thirds are the floor(n/3) cases with the highest and lowest forecast; the plan's fewer-than-30-cases rule is reported as not observable.
- Size: unusual move +0.45 % (t 0.38, the cases of one day together: 183 days) per case over 10 bars, -0.017 of the coin's usual move (14.09 %); normal drift in its direction +1.65 %, total +2.10 %; 247 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.445 (below 1), 88 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week_1d`
Measure: `measure.py`
