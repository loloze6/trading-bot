---
plan: 070-01.g1_calm-decline-long-run-break_1d
idea: 070-01.g1_calm-decline-long-run-break
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (484 of 484; 90 % needed).
Evidence:
- Main measure: abs(forecast)-weighted mean short next-day excess return on bars with forecast < 0: 0.0101081; t of the weighted mean, cases of one day summed: 3.42929 (threshold: positive with t >= 2 to confirm; negative with t <= -2 to reject; over at least 30 case-days)
- Supporting check: mean next-day excess return after breaks of >=2 down days minus after breaks of a single down day, falling calm bars: -0.00978743, passed: True
- Counts: case-days: 276, cases: 479, breaks of 2+ down days: 458, breaks of a single down day: 489
- Decided by: The main measure is positive with t >= 2 over at least 30 case-days, and the supporting check is below 0.
- Reading: The t of the weighted mean uses a day-clustered standard error (weighted deviations summed per UTC day, small-sample factor G/(G-1)); case-days are the distinct UTC days with a short case having a next close in the window; the supporting check reads falling calm from the regime_trend/regime_agitation columns, defines down/up days as a close below/above the previous close, and leaves out runs that reach the window's first bar.
- Size: unusual move +1.01 % (t 3.44, the cases of one day together: 276 days) per case over 1 bars, 0.204 of the coin's usual move (4.73 %); normal drift in its direction -0.13 %, total +0.88 %; 479 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.004339 on the check folds against +0.01011 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1_calm-decline-long-run-break_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/070-01.g1_calm-decline-long-run-break_1d`
Measure: `measure.py`
