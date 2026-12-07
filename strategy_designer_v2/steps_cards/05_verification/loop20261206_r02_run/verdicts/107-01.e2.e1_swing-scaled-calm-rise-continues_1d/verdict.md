---
plan: 107-01.e2.e1_swing-scaled-calm-rise-continues_1d
idea: 107-01.e2.e1_swing-scaled-calm-rise-continues
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast (in-regime grid): 0.00395371; OLS slope t, day-clustered: 2.1291 (threshold: t >= 2 confirms (with upper-minus-lower > 0); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess return, forecast above vs at/below median of positive forecasts: 0.0418054, passed: True
- Counts: in-regime grid cases with forecast above 0: 185, distinct days of those cases: 97, in-regime grid cases (regression): 299, distinct days (regression): 133
- Decided by: The slope's t is 2 or more and the upper-minus-lower difference is positive.
- Reading: Grid of bars 0,10,20,... per window with the 10-bar return inside the window; drift is each coin's mean grid 10-bar return over all its windows and regimes; the regression uses all in-regime grid cases including forecast 0, with residual scores summed per UTC day (cluster SE with G/(G-1) correction); the lower group includes zero forecasts; the plan's minimum counts, when unmet, give 'not observable'.
- Size: unusual move +0.99 % (t 0.65, the cases of one day together: 190 days) per case over 10 bars, 0.057 of the coin's usual move (16.91 %); normal drift in its direction +1.72 %, total +2.70 %; 250 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (34 cases, 34 days)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01.e2.e1_swing-scaled-calm-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-01.e2.e1_swing-scaled-calm-rise-continues_1d`
Measure: `measure.py`
