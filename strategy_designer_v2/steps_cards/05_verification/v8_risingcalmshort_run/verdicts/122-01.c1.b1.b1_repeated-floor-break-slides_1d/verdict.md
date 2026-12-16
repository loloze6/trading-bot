---
plan: 122-01.c1.b1.b1_repeated-floor-break-slides_1d
idea: 122-01.c1.b1.b1_repeated-floor-break-slides
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (68 of 68; 90 % needed).
Evidence:
- Main measure: mean unusual move per short bet over 20 bars (signed for the short): 0.0438295; t of the mean, cases of one day summed: 1.78021 (threshold: confirm: mean > 0 with day-clustered t >= 2 and larger-minus-smaller difference > 0; reject: t <= -2 or difference Welch t <= -2)
- Supporting check: larger-size half minus smaller-size half mean unusual move: None, passed: None
- Counts: cases: 41, distinct days: 34
- Decided by: Inconclusive: the main t is between -2 and 2 and no reject rule is met.
- Reading: Floor recomputed per window from the prior 20 lows (bars with fewer than 20 prior bars in the window are left out of the agreement); a case is the first short bet in each 20-bar grid cell with a full 20-bar return in its window; the day t sums deviations from the mean per day with a D/(D-1) correction; the larger-size half is cases with |forecast| strictly above the median, the smaller half the rest; minimum counts not reached give 'not observable'.
- Size: unusual move +4.38 % (t 1.81, the cases of one day together: 34 days) per case over 20 bars, 0.179 of the coin's usual move (23.02 %); normal drift in its direction -2.76 %, total +1.62 %; 41 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.780 (not below 1), 41 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/122-01.c1.b1.b1_repeated-floor-break-slides_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/122-01.c1.b1.b1_repeated-floor-break-slides_1d`
Measure: `measure.py`
