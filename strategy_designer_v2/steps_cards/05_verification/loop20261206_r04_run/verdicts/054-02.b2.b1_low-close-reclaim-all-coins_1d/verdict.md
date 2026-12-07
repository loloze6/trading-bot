---
plan: 054-02.b2.b1_low-close-reclaim-all-coins_1d
idea: 054-02.b2.b1_low-close-reclaim-all-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (72 of 72; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean unusual 5-day move (vs coin's mean 5-day return): 0.00463337; t of weighted mean, same-day cases pooled: 0.196641 (threshold: confirm: > 0 with t >= 2 and supporting difference > 0; reject: < 0 with t <= -2)
- Supporting check: mean unusual move, forecast above minus below median (Welch): -0.0512114, passed: False
- Counts: cases: 41, distinct days: 31
- Decided by: t between -2 and 2 (neither confirm nor reject rule met): inconclusive No effect (common/verdicts.md): t in the idea's direction +0.197 (below 1), 41 cases (30 needed).
- Reading: situation recomputed per window as low below the minimum low of the 30 prior bars (bar t excluded) with close at or above it, long side; active bars in a window's first 30 rows cannot be verified and are left out of the agreement share; a case is a bar whose forecast is at least 2 points above the previous bar's (0 before a window's first bar), dropped if within 5 bars after the last kept case in the same window or if t+5 falls outside the window; the coin's drift is the mean of its non-overlapping 5-day returns over all windows; the t clusters the forecast-weighted deviations by calendar day; cases at the median forecast are in neither supporting group.
- Size: unusual move +2.11 % (t 0.91, the cases of one day together: 34 days) per case over 5 bars, 0.195 of the coin's usual move (11.92 %); normal drift in its direction +0.40 %, total +2.50 %; 49 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.197 (below 1), 41 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/054-02.b2.b1_low-close-reclaim-all-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/054-02.b2.b1_low-close-reclaim-all-coins_1d`
Measure: `measure.py`
