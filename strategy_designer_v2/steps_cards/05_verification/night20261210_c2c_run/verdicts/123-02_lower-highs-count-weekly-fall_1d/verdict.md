---
plan: 123-02_lower-highs-count-weekly-fall_1d
idea: 123-02_lower-highs-count-weekly-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2577 of 2577; 90 % needed).
Evidence:
- Main measure: OLS slope of drift-adjusted 7-day short gain on |forecast|: -0.000669974; OLS slope t: -0.289865 (threshold: confirm: slope > 0 with t >= 2 over >= 100 cases; reject: slope < 0 with t <= -2 over >= 100 cases)
- Supporting check: slope on drift-adjusted short gain close[t+1] to close[t+7] above 0: 0.000996554, passed: True
- Counts: non-overlapping in-regime cases: 365
- Decided by: The main slope has |t| < 2. No effect (common/verdicts.md): t in the idea's direction -0.290 (below 1), 365 cases (30 needed).
- Reading: Cases are falling-agitated bars at positions 0, 7, 14, ... of each window with a 7-bar return inside the window, flat in-regime bars included with |forecast| = 0; the coin's drift is its mean 7-day return on the same grid over all its windows, and the days-2-to-7 slope is drift-adjusted the same way with the coin's mean close[t+1]-to-close[t+7] return; the t is the ordinary OLS slope t.
- Size: unusual move -1.17 % (t -1.26, the cases of one day together: 178 days) per case over 7 bars, -0.095 of the coin's usual move (13.90 %); normal drift in its direction -0.80 %, total -1.97 %; 250 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.290 (below 1), 365 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/123-02_lower-highs-count-weekly-fall_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/123-02_lower-highs-count-weekly-fall_1d`
Measure: `measure.py`
