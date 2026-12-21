---
plan: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d
idea: 133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (12106 of 12106; 90 % needed).
Evidence:
- Main measure: mean of forecast x (20-bar forward return minus coin's mean 20-bar return), calm bars on non-overlapping 20-bar grid: 0.0265685; t of the mean, cases of one day summed: 0.133124 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 100 cases)
- Supporting check: none
- Counts: non-overlapping calm cases: 560, days: 125
- Decided by: Inconclusive: t is strictly between -2 and 2 (or not computable) with at least 100 cases. No effect (common/verdicts.md): t in the idea's direction +0.133 (below 1), 560 cases (30 needed).
- Reading: Situation check: an active bar agrees when the sign of the raw scaled_ret20 value equals the forecast's sign; the coin's mean 20-bar return is the mean of its non-overlapping grid returns over all its windows (all bars, not only calm); every calm grid bar with a forward return in its window is a case, including forecast 0; the day-clustered t uses a D/(D-1) correction.
- Size: unusual move -0.61 % (t -0.42, the cases of one day together: 321 days) per case over 20 bars, -0.036 of the coin's usual move (23.14 %); normal drift in its direction -0.23 %, total -0.84 %; 597 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.133 (below 1), 560 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1.e2.b1_calm-scaled-month-persists-both_1d`
Measure: `measure.py`
