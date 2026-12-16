---
plan: 133-04.b2.b1_down-volume-share-more-coins_1d
idea: 133-04.b2.b1_down-volume-share-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1677 of 1677; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean excess 5-bar fall (sign flipped), before costs: 0.0010863; t of the weighted mean, cases of one day summed: 0.127962 (threshold: t >= 2 (confirm) or t <= -2 (reject) over at least 30 independent days)
- Supporting check: mean excess fall below median forecast minus at/above median: 0.0180683, passed: True
- Counts: independent days with a case: 202, cases: 323
- Decided by: t is between -2 and 2 (or not computable). No effect (common/verdicts.md): t in the idea's direction +0.128 (below 1), 202 cases (30 needed).
- Reading: The situation is checked as: the 10-bar return computed from closes inside the window above 0 and the recorded down-day volume share above 0, with a negative forecast; active bars in a window's first 10 rows (no 10-bar return inside the window) are left out of the check; cases are grid bars with a forecast below 0 and a full 5-bar return inside the window, the coin's mean 5-bar return is taken on the same grid over all its windows, the weighted mean's t uses per-day summed weighted deviations, the supporting check uses unweighted group means, and independent days are distinct UTC dates with a case.
- Size: unusual move -0.65 % (t -1.04, the cases of one day together: 289 days) per case over 5 bars, -0.061 of the coin's usual move (11.92 %); normal drift in its direction -0.71 %, total -1.36 %; 366 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.128 (below 1), 202 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-04.b2.b1_down-volume-share-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-04.b2.b1_down-volume-share-more-coins_1d`
Measure: `measure.py`
