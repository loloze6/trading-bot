---
plan: 133-01_feeble-rebound-after-sharp-drop_1d
idea: 133-01_feeble-rebound-after-sharp-drop
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean short-signed excess 5-bar return: 0.00673151; t of the weighted mean, same-day cases clustered: 0.448496 (threshold: confirm: > 0 with t >= 2 (and the check passes); reject: < 0 with t <= -2)
- Supporting check: slope of short-signed excess return on recovered share (t <= -1.5): -0.0376484, passed: False
- Counts: cases (case days): 34, cases: 51
- Decided by: The main t lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction +0.448 (below 1), 34 cases (30 needed).
- Reading: A case is a short bet (forecast falling at least 2 points below its least-short level since the last bet, from 0 after a flat or side change), taken once per 5-bar grid cell of each window, weighted by |forecast|; drift is the coin's mean non-overlapping 5-bar return over all its windows; the main t sums weighted deviations per UTC day; the supporting slope's t is the ordinary OLS t; the 30-case minimum counts distinct case days.
- Size: unusual move +0.31 % (t 0.20, the cases of one day together: 34 days) per case over 5 bars, 0.045 of the coin's usual move (11.92 %); normal drift in its direction -0.61 %, total -0.31 %; 51 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.448 (below 1), 34 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/133-01_feeble-rebound-after-sharp-drop_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/133-01_feeble-rebound-after-sharp-drop_1d`
Measure: `measure.py`
