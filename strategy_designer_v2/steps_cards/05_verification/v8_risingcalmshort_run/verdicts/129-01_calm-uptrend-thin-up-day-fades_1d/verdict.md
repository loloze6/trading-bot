---
plan: 129-01_calm-uptrend-thin-up-day-fades_1d
idea: 129-01_calm-uptrend-thin-up-day-fades
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (932 of 932; 90 % needed).
Evidence:
- Main measure: mean 5-bar short-direction excess return (vs coin drift): 0.00751168; t of the mean, cases summed per day: 1.65436 (threshold: confirm: mean > 0 with t >= 2 and positive slope on |forecast|; reject: mean < 0 with t <= -2; at least 30 distinct days with cases)
- Supporting check: slope of short-direction excess return on |forecast|: 0.000863321, passed: True
- Counts: cases: 441, distinct days with cases: 299
- Decided by: t is between -2 and 2 (or not computable): neither confirmed nor rejected.
- Reading: Situation checked as 1-day close change > 0 and volume below its prior 30-bar mean (recorded thin_volume log ratio < 0 where present, else from volumes inside the window), bars without a previous close or 30 prior volumes left out; a case is the first short bet (|forecast| rising >= 2 from its lowest short level since the last bet) in each 5-bar grid cell of its window, its t clusters cases by UTC day, and fewer than 30 case days is reported as 'not observable'.
- Size: unusual move +0.75 % (t 1.66, the cases of one day together: 299 days) per case over 5 bars, 0.071 of the coin's usual move (11.92 %); normal drift in its direction -0.71 %, total +0.04 %; 441 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.654 (not below 1), 299 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/129-01_calm-uptrend-thin-up-day-fades_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/129-01_calm-uptrend-thin-up-day-fades_1d`
Measure: `measure.py`
