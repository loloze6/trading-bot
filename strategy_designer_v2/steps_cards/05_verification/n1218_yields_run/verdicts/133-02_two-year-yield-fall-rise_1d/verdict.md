---
plan: 133-02_two-year-yield-fall-rise_1d
idea: 133-02_two-year-yield-fall-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of the slope of date-level 20-bar excess coin return on forecast: 0.669356; OLS slope t: 0.669356 (threshold: confirm: slope > 0 with t >= 2.0; reject: slope < 0 with t <= -2.0; at least 100 grid dates)
- Supporting check: none
- Counts: grid dates: 165
- Decided by: The slope's t lies between -2.0 and 2.0 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.669 (below 1), 165 cases (30 needed).
- Reading: Grid dates are the timestamps of each window's bars 0, 20, 40, ... (with t+20 in the window), pooled across coins; a date's forecast is the mean forecast of the coins on it; the coin's mean 20-bar return is the mean of its grid returns over all its windows; the slope's t is the OLS slope over its standard error.
- Size: unusual move +0.38 % (t 0.21, the cases of one day together: 145 days) per case over 20 bars, 0.007 of the coin's usual move (25.15 %); normal drift in its direction -0.30 %, total +0.08 %; 1096 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.669 (below 1), 165 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_yields_run/plans/133-02_two-year-yield-fall-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_yields_run/backtests/133-02_two-year-yield-fall-rise_1d`
Measure: `measure.py`
