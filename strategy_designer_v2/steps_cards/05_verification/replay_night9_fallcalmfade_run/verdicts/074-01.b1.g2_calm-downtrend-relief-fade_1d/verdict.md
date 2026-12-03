---
plan: 074-01.b1.g2_calm-downtrend-relief-fade_1d
idea: 074-01.b1.g2_calm-downtrend-relief-fade
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (484 of 484; 90 % needed).
Evidence:
- Main measure: mean short-signed next-day excess return on short bars: 0.0101081; t of the mean, cases of one day pooled: 3.42929 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: slope of short-signed excess return on raw depth value: 0.00770378, passed: True
- Counts: case-days: 276, cases: 479
- Decided by: The main mean is positive with t >= 2 over at least 30 case-days, and the supporting slope is above 0.
- Reading: Situation checked from closes inside each window (close > previous close, and the two closes before each below their predecessor), active bars in a window's first 3 rows left out as unverifiable; next-day return inside the window; the coin's mean daily return over all its windows; t clusters the cases of one calendar day (deviations summed per day, days as units); case-days = distinct UTC days with a case; slope by ordinary least squares of the short-signed excess on the raw depth value.
- Size: unusual move +1.01 % (t 3.44, the cases of one day together: 276 days) per case over 1 bars, 0.204 of the coin's usual move (4.73 %); normal drift in its direction -0.13 %, total +0.88 %; 479 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.004339 on the check folds against +0.01011 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.g2_calm-downtrend-relief-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/backtests/074-01.b1.g2_calm-downtrend-relief-fade_1d`
Measure: `measure.py`
