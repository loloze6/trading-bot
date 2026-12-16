---
plan: 133-04_absorbed-supply-drift-fall_1d
idea: 133-04_absorbed-supply-drift-fall
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1677 of 1677; 90 % needed).
Evidence:
- Main measure: cluster-by-day t of slope of excess 3-bar return on abs(forecast): -0.00158799; slope t, day-clustered: -1.63824 (threshold: confirm t <= -2 (with top-third mean excess < 0); reject t >= +2; else inconclusive)
- Supporting check: top-third by abs(forecast) mean excess 3-bar return < 0: -0.00727357, passed: True
- Counts: independent active cases: 542, coins: 12
- Decided by: The slope's t lies between -2 and +2.
- Reading: 10-day return recomputed from each window's closes (falling back to the detector's 'trending' on a window's first 10 bars), down-day share from last_history_value (recomputed from prices where missing); top third = the ceil(n/3) cases with the largest abs(forecast); slope t uses day-clustered standard errors; the plan's minimum of 100 cases across 6 coins is applied as 'not observable'.
- Size: unusual move -0.52 % (t -1.28, the cases of one day together: 356 days) per case over 3 bars, -0.066 of the coin's usual move (8.91 %); normal drift in its direction -0.43 %, total -0.96 %; 448 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.638 (not below 1), 542 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-04_absorbed-supply-drift-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04_absorbed-supply-drift-fall_1d`
Measure: `measure.py`
