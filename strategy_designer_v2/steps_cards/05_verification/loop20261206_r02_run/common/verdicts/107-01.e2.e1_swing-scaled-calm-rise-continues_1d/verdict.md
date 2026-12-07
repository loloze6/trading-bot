---
plan: 107-01.e2.e1_swing-scaled-calm-rise-continues_1d
idea: 107-01.e2.e1_swing-scaled-calm-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3092 of 3092; 90 % needed).
Evidence:
- Main measure: slope of excess 10-bar return on forecast (in-regime grid): 0.00293017; OLS slope t, day-clustered: 1.97664 (threshold: t >= 2 confirms (with upper-minus-lower > 0); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess return, forecast above vs at/below median of positive forecasts: 0.0327083, passed: True
- Counts: in-regime grid cases with forecast above 0: 292, distinct days of those cases: 123, in-regime grid cases (regression): 482, distinct days (regression): 167
- Decided by: The slope's t lies between -2 and 2.
- Reading: Grid of bars 0,10,20,... per window with the 10-bar return inside the window; drift is each coin's mean grid 10-bar return over all its windows and regimes; the regression uses all in-regime grid cases including forecast 0, with residual scores summed per UTC day (cluster SE with G/(G-1) correction); the lower group includes zero forecasts; the plan's minimum counts, when unmet, give 'not observable'.
- Size: unusual move +0.85 % (t 0.68, the cases of one day together: 262 days) per case over 10 bars, 0.044 of the coin's usual move (16.68 %); normal drift in its direction +1.48 %, total +2.33 %; 394 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.977 (not below 1), 123 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01.e2.e1_swing-scaled-calm-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/107-01.e2.e1_swing-scaled-calm-rise-continues_1d`
Measure: `measure.py`
