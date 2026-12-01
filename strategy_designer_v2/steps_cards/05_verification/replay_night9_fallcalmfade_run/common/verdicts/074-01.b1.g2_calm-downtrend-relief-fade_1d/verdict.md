---
plan: 074-01.b1.g2_calm-downtrend-relief-fade_1d
idea: 074-01.b1.g2_calm-downtrend-relief-fade
fit: exact
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1239 of 1239; 90 % needed).
Evidence:
- Main measure: mean short-signed next-day excess return on short bars: 0.00215975; t of the mean, cases of one day pooled: 1.1282 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: slope of short-signed excess return on raw depth value: 0.00310335, passed: True
- Counts: case-days: 475, cases: 1230
- Decided by: The t lies between -2 and 2 (or cannot be computed) with at least 30 case-days.
- Reading: Situation checked from closes inside each window (close > previous close, and the two closes before each below their predecessor), active bars in a window's first 3 rows left out as unverifiable; next-day return inside the window; the coin's mean daily return over all its windows; t clusters the cases of one calendar day (deviations summed per day, days as units); case-days = distinct UTC days with a case; slope by ordinary least squares of the short-signed excess on the raw depth value.
- Size: unusual move +0.22 % (t 1.13, the cases of one day together: 475 days) per case over 1 bars, 0.046 of the coin's usual move (4.82 %); normal drift in its direction -0.06 %, total +0.15 %; 1227 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.128 (not below 1), 475 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/074-01.b1.g2_calm-downtrend-relief-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/074-01.b1.g2_calm-downtrend-relief-fade_1d`
Measure: `measure.py`
