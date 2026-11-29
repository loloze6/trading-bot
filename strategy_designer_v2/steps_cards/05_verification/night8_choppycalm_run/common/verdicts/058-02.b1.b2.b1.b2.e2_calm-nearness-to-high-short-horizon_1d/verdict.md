---
plan: 058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d
idea: 058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 3-day return on forecast, in-profile grid cases: 0.000582152; OLS slope t: 3.91993 (threshold: confirm: slope t >= 2 with top-minus-bottom > 0; reject: slope t <= -2)
- Supporting check: top-third minus bottom-third mean excess 3-day return (Welch t 3.408): 0.00697668, passed: True
- Counts: grid cases: 7393, active bars: 22652
- Decided by: The slope's t is 2 or more and the top-minus-bottom difference is above 0.
- Reading: Calm profile read as regime other than 'chop'; the coin's mean 3-day return is taken on the same non-overlapping grid over all its windows; thirds are the n//3 lowest and highest forecasts after a stable sort, pooled across coins; the plan's 'inconclusive' under 300 cases is reported as 'not observable' per the workflow.
- Size: unusual move +0.20 % (t 0.88, the cases of one day together: 1427 days) per case over 3 bars, 0.022 of the coin's usual move (8.47 %); normal drift in its direction +0.32 %, total +0.52 %; 3799 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d.md`
Record: `steps_cards/04_backtest/night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.e2_calm-nearness-to-high-short-horizon_1d`
Measure: `measure.py`
