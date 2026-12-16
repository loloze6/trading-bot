---
plan: 133-01_up-day-volume-share-rise_1d
idea: 133-01_up-day-volume-share-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1962 of 1962; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return on forecast (rising calm, non-overlapping grid): 0.00096129; OLS slope t: 1.32989 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2)
- Supporting check: none
- Counts: grid bars in the regime: 616, grid bars in the regime with forecast above 0: 370
- Decided by: The slope's t lies between -2 and 2, neither a confirm nor a reject.
- Reading: Up days are closes above the previous close when the raw share must be recomputed; a grid bar counts toward the minimums only if its 5-bar forward return lies inside its window; the coin's mean 5-bar return is taken over all grid bars of all its windows; the slope's t is the ordinary OLS t.
- Size: unusual move +0.84 % (t 1.09, the cases of one day together: 267 days) per case over 5 bars, 0.065 of the coin's usual move (11.88 %); normal drift in its direction +0.90 %, total +1.74 %; 348 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.330 (not below 1), 370 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01_up-day-volume-share-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01_up-day-volume-share-rise_1d`
Measure: `measure.py`
