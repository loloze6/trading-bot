---
plan: 133-01_down-day-volume-share-fall_1d
idea: 133-01_down-day-volume-share-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1267 of 1267; 90 % needed).
Evidence:
- Main measure: mean of (forecast/10) x (next-day return minus coin mean daily return), summed per day: 0.00167263; t of the mean across days: 0.686681 (threshold: confirm if t >= 2 over at least 100 days with correlation > 0; reject if t <= -2 over at least 100 days)
- Supporting check: correlation of forecast with next-day excess return above 0: 0.00712683, passed: True
- Counts: distinct days holding a nonzero forecast: 759, cases: 1249
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.687 (below 1), 1249 cases (30 needed).
- Reading: Situation taken as the recorded raw centred down-day volume share above 0 with a negative forecast; days are UTC calendar days of the bar's timestamp, the 100-day minimum counts distinct days with a rising calm case having a next-day return, and the correlation is Pearson over the case bars.
- Size: unusual move -0.03 % (t -0.11, the cases of one day together: 373 days) per case over 1 bars, -0.000 of the coin's usual move (5.30 %); normal drift in its direction -0.15 %, total -0.17 %; 512 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.687 (below 1), 1249 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-01_down-day-volume-share-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-01_down-day-volume-share-fall_1d`
Measure: `measure.py`
