---
plan: 133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d
idea: 133-03.b1.b2.b1.b1.g1_calm-broken-low-fade
fit: adapted
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (2273 of 2273; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side excess 10-bar return: 0.00767262; t of the weighted mean, same-day cases pooled: 0.462559 (threshold: weighted mean above 0 with t >= 2 (and Spearman > 0) to confirm; t <= -2 to reject)
- Supporting check: Spearman(|forecast|, short-side excess): -0.0322539, passed: False
- Counts: grid cases: 239, days: 115
- Decided by: the t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.463 (below 1), 239 cases (30 needed).
- Reading: situation recomputed only on active bars with a full 90-bar lookback inside their window (swing lows with 2 bars each side, confirmed before bar t, counted within 2 % either side of the lowest swing low at or above the close), expected side short; drift is the coin's mean 10-bar return on the non-overlapping grid of all its windows, and the weighted mean's t sums the weighted deviations per day (n days, ddof 1 scaling).
- Size: unusual move +0.27 % (t 0.29, the cases of one day together: 328 days) per case over 10 bars, 0.023 of the coin's usual move (16.70 %); normal drift in its direction -0.69 %, total -0.42 %; 431 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.463 (below 1), 239 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b2.b1.b1.g1_calm-broken-low-fade_1d`
Measure: `measure.py`
