---
plan: 127-02_heavy-volume-less-stretch-rises_1d
idea: 127-02_heavy-volume-less-stretch-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (3704 of 3704; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-day return on forecast (same-day cases averaged): -0.00132868; OLS slope t: -0.900332 (threshold: confirm: t >= 2 with supporting check passed and >= 100 cases; reject: t <= -2 with >= 100 cases)
- Supporting check: forecast-weighted mean excess 5-day return > 0: 0.0112877, passed: True
- Counts: cases: 719, days: 336, active bars checked: 2733
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.900 (below 1), 719 cases (30 needed).
- Reading: Situation recomputed from prices as volume over the mean of the 30 prior bars of the same window (the detector's vr is not recorded), active bars without 30 prior bars in the window left out of the check; 'cases' are the coin grid bars (positions 0, 5, 10, ... of each window) with forecast above 0 and a full 5-bar return in the window, the coin's mean is over all its grid bars in all windows, the slope's t is the OLS t on the day-averaged cases, and the supporting check weights each case by its forecast.
- Size: unusual move +0.94 % (t 1.65, the cases of one day together: 858 days) per case over 5 bars, 0.059 of the coin's usual move (11.99 %); normal drift in its direction +0.84 %, total +1.78 %; 1339 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.900 (below 1), 719 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-02_heavy-volume-less-stretch-rises_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-02_heavy-volume-less-stretch-rises_1d`
Measure: `measure.py`
