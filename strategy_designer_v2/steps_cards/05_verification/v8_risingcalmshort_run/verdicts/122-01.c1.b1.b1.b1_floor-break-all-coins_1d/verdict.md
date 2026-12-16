---
plan: 122-01.c1.b1.b1.b1_floor-break-all-coins_1d
idea: 122-01.c1.b1.b1.b1_floor-break-all-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (68 of 68; 90 % needed).
Evidence:
- Main measure: mean short unusual 20-bar move of the cases: 0.0438295; t of the mean, cases of one day pooled: 1.78021 (threshold: confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: t <= -2 or supporting Welch t <= -2)
- Supporting check: larger-|forecast| half minus smaller half, short unusual move (Welch t n/a): None, passed: None
- Counts: cases: 41, distinct days: 34
- Decided by: Neither the confirm nor the reject rule is met, so the result is inconclusive.
- Reading: Situation computed from prices as close < min(low) of the prior 20 bars inside the window, with active bars in a window's first 20 rows (no full prior 20 bars recorded) left out of the agreement; a case is the first short bet per 20-bar grid cell of each window (forecast falling at least 2 points below its least-negative level since the last bet, reset at 0), entered at that bar's close and dropped if 20 bars do not follow in the window; the drift is the coin's mean non-overlapping 20-bar return over all its windows; the day-pooled t uses a G/(G-1) cluster correction; the larger half is the cases with |forecast| strictly above the median.
- Size: unusual move +4.38 % (t 1.81, the cases of one day together: 34 days) per case over 20 bars, 0.179 of the coin's usual move (23.02 %); normal drift in its direction -2.76 %, total +1.62 %; 41 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.780 (not below 1), 41 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/122-01.c1.b1.b1.b1_floor-break-all-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/122-01.c1.b1.b1.b1_floor-break-all-coins_1d`
Measure: `measure.py`
