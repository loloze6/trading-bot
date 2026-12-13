---
plan: 101-01.b2_deep-slip-ten-day-decline_1d
idea: 101-01.b2_deep-slip-ten-day-decline
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3342 of 3342; 90 % needed).
Evidence:
- Main measure: slope of drift-removed 10-bar return on |forecast| (rising calm cases, 10-bar grid): -0.000665175; slope t, clustered by day: -0.637883 (threshold: confirm: slope < 0 with t <= -2; reject: slope > 0 with t >= +2; otherwise inconclusive)
- Supporting check: deepest third mean short-side drift-removed 10-bar return: 0.0222356, passed: True
- Counts: grid cases: 313, distinct days: 130, deepest third cases: 122
- Decided by: The slope's t lies between -2 and +2 (or cannot be computed): inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.638 (below 1), 122 cases (30 needed).
- Reading: The situation is the raw slip below 0 (close under its 20-day high) with a negative forecast; the slope's t is the OLS slope over a standard error clustered by day (each day's score contributions summed, G/(G-1) correction); the deepest third is the cases with |forecast| at or above its 2/3 quantile (ties included); the coin's drift is the mean of its 10-bar grid returns over all its windows; below the plan's minimum counts the status is 'not observable'.
- Size: unusual move -0.73 % (t -0.74, the cases of one day together: 240 days) per case over 10 bars, -0.048 of the coin's usual move (16.88 %); normal drift in its direction -1.68 %, total -2.40 %; 348 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.638 (below 1), 122 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/101-01.b2_deep-slip-ten-day-decline_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-01.b2_deep-slip-ten-day-decline_1d`
Measure: `measure.py`
