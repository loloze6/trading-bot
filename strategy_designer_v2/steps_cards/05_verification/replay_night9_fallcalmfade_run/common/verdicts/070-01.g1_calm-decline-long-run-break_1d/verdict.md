---
plan: 070-01.g1_calm-decline-long-run-break_1d
idea: 070-01.g1_calm-decline-long-run-break
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1239 of 1239; 90 % needed).
Evidence:
- Main measure: abs(forecast)-weighted mean short next-day excess return on bars with forecast < 0: 0.00215916; t of the weighted mean, cases of one day summed: 1.1279 (threshold: positive with t >= 2 to confirm; negative with t <= -2 to reject; over at least 30 case-days)
- Supporting check: mean next-day excess return after breaks of >=2 down days minus after breaks of a single down day, falling calm bars: -0.00433219, passed: True
- Counts: case-days: 475, cases: 1230, breaks of 2+ down days: 1158, breaks of a single down day: 1056
- Decided by: The main measure's t is between -2 and 2.
- Reading: The t of the weighted mean uses a day-clustered standard error (weighted deviations summed per UTC day, small-sample factor G/(G-1)); case-days are the distinct UTC days with a short case having a next close in the window; the supporting check reads falling calm from the regime_trend/regime_agitation columns, defines down/up days as a close below/above the previous close, and leaves out runs that reach the window's first bar.
- Size: unusual move +0.22 % (t 1.13, the cases of one day together: 475 days) per case over 1 bars, 0.046 of the coin's usual move (4.82 %); normal drift in its direction -0.06 %, total +0.15 %; 1230 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.128 (not below 1), 475 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1_calm-decline-long-run-break_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.g1_calm-decline-long-run-break_1d`
Measure: `measure.py`
