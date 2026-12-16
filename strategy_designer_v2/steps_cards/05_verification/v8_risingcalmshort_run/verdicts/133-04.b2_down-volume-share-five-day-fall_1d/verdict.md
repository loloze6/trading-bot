---
plan: 133-04.b2_down-volume-share-five-day-fall_1d
idea: 133-04.b2_down-volume-share-five-day-fall
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (310 of 310; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean excess 5-bar fall (negated return minus coin mean), non-overlapping grid: 0.0303977; t of the weighted mean, deviations summed per day: 3.13579 (threshold: > 0 with t >= 2 over at least 30 cases on at least 20 days (confirm); < 0 with t <= -2 (reject))
- Supporting check: mean excess fall, |forecast| above median minus below median: -0.00929485, passed: False
- Counts: cases: 62, distinct days: 54
- Decided by: A confirming t where the supporting check fails is inconclusive.
- Reading: 10-day return taken as close[t]/close[t-10]-1 inside the window (the detector's 'trending' slot on a window's first 10 bars), the share from the recorded raw value (recomputed from prices where missing); the t is the weighted mean over its standard error with weighted deviations summed per UTC day; the supporting check compares unweighted mean excess falls of cases with |forecast| strictly above vs strictly below the median, failing if either group is empty.
- Size: unusual move +1.29 % (t 1.65, the cases of one day together: 105 days) per case over 5 bars, 0.146 of the coin's usual move (11.92 %); normal drift in its direction -0.74 %, total +0.55 %; 108 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.136 (not below 1), 62 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-04.b2_down-volume-share-five-day-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04.b2_down-volume-share-five-day-fall_1d`
Measure: `measure.py`
