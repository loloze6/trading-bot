---
plan: 133-04.b1.b1_down-volume-share-more-coins_1d
idea: 133-04.b1.b1_down-volume-share-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1677 of 1677; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side excess 10-bar return: -0.00668827; t of the weighted mean, cases of one day summed: -0.433879 (threshold: confirm: above 0 with t >= 2 (cases of one day summed) and Spearman > 0; reject: below 0 with t <= -2)
- Supporting check: Spearman(|forecast|, short-side excess return): 0.189505, passed: True
- Counts: cases: 160, distinct days: 99
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.434 (below 1), 160 cases (30 needed).
- Reading: The 10-day return is recomputed as close[t]/close[t-10]-1 inside each window, and active bars without 10 earlier bars in their window are left out of the agreement; cases are the bars at grid positions 0, 10, 20, ... of each window with a forecast below 0 and a close 10 bars later in the same window, the coin's mean is that of all its non-overlapping 10-bar returns over all windows, the t uses the weighted deviations summed per UTC day, and the plan's 'fewer than 30 cases on at least 20 distinct days' is read as needing at least 30 cases and at least 20 days.
- Size: unusual move -0.90 % (t -0.77, the cases of one day together: 206 days) per case over 10 bars, -0.051 of the coin's usual move (16.48 %); normal drift in its direction -1.36 %, total -2.27 %; 258 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.434 (below 1), 160 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-04.b1.b1_down-volume-share-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04.b1.b1_down-volume-share-more-coins_1d`
Measure: `measure.py`
