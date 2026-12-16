---
plan: 133-02.e2.e3_heavy-down-day-absorbed_1d
idea: 133-02.e2.e3_heavy-down-day-absorbed
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1520 of 1520; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move of long bets in rising calm (return minus coin's mean 3-bar return): 0.00166374; t of the mean, cases of one day taken together: 0.43163 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases and 60 distinct days)
- Supporting check: OLS slope of unusual 3-bar move on entry forecast: 0.000946683, passed: True
- Counts: cases: 857, distinct days: 504
- Decided by: The t of the mean unusual 3-bar move is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.432 (below 1), 857 cases (30 needed).
- Reading: The down day is close below the prior close inside the same window, and active bars on a window's first row (no prior close in the record) are left out of the check; a case is a forecast rise of at least 2 points on the long side from its lowest level since the last bet (from 0 after a flat) on a rising-calm bar, the first such bet per cell of a 3-bar grid counted from each window's first row; the coin's mean 3-bar return is taken on the non-overlapping grid of all its windows; the t sums the deviations per UTC day (cluster-robust, with a G/(G-1) correction); the slope is OLS of the unusual move on the entry forecast.
- Size: unusual move +0.17 % (t 0.43, the cases of one day together: 504 days) per case over 3 bars, 0.015 of the coin's usual move (8.91 %); normal drift in its direction +0.56 %, total +0.72 %; 857 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.432 (below 1), 857 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e2.e3_heavy-down-day-absorbed_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02.e2.e3_heavy-down-day-absorbed_1d`
Measure: `measure.py`
