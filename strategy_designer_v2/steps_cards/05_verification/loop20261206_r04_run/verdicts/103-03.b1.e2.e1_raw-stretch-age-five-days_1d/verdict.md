---
plan: 103-03.b1.e2.e1_raw-stretch-age-five-days_1d
idea: 103-03.b1.e2.e1_raw-stretch-age-five-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1902 of 1902; 90 % needed).
Evidence:
- Main measure: slope of 5-day excess return on raw stretch age: 4.0731e-05; slope t (day-clustered): 0.229854 (threshold: confirm: slope t >= +2 and old-minus-young Welch t >= +2; reject: either t <= -2)
- Supporting check: old minus young mean excess 5-day return (Welch t): 1.55487, passed: False
- Counts: grid cases: 365, separate stretches: 64, days: 156, old cases: 182, young cases: 183
- Decided by: Neither rule met: the t values do not both reach +2 and neither falls to -2 or less. No effect (common/verdicts.md): t in the idea's direction +0.230 (below 1), 182 cases (30 needed).
- Reading: The situation is a bar whose recorded raw stretch age is 1 or more on the long side; the coin's mean 5-day return is taken on the same non-overlapping grid of all its windows; cases lacking a recorded raw age are left out; the slope's t is OLS with day-clustered errors (scores summed per day, factor G/(G-1)); a separate stretch is a run of consecutive falling-agitated bars within one coin's window; the plan's 'inconclusive' for too few cases is reported as 'not observable' as the workflow requires.
- Size: unusual move -0.54 % (t -0.49, the cases of one day together: 77 days) per case over 5 bars, -0.041 of the coin's usual move (11.37 %); normal drift in its direction +0.66 %, total +0.12 %; 100 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.230 (below 1), 182 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2.e1_raw-stretch-age-five-days_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e2.e1_raw-stretch-age-five-days_1d`
Measure: `measure.py`
