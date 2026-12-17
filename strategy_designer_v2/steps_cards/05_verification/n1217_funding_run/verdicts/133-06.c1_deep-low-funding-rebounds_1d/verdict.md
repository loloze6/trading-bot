---
plan: 133-06.c1_deep-low-funding-rebounds_1d
idea: 133-06.c1_deep-low-funding-rebounds
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-day return of long grid cases over the coin's mean 3-day return: -0.000486315; t of the mean, cases of one day taken together: -0.0689505 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 30 grid cases)
- Supporting check: mean excess return, upper half minus lower half of forecast (split at median): 0.0140848, passed: True
- Counts: grid cases: 270, days: 177
- Decided by: The t of the mean excess 3-day return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.069 (below 1), 270 cases (30 needed).
- Reading: Situation read as the recorded detector regime 'mean_reversion' with a positive recorded gap on the long side; the grid is positions 0,3,6,... of each window with cases where forecast > 0 and a full 3-bar return inside the window, the coin's mean 3-day return is over all its grid cells in all windows, the t clusters deviations by calendar day, and the median split puts forecasts above the median in the upper half and the rest in the lower half.
- Size: unusual move +0.23 % (t 0.42, the cases of one day together: 404 days) per case over 3 bars, 0.017 of the coin's usual move (9.25 %); normal drift in its direction +0.32 %, total +0.55 %; 597 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.069 (below 1), 270 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-06.c1_deep-low-funding-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06.c1_deep-low-funding-rebounds_1d`
Measure: `measure.py`
