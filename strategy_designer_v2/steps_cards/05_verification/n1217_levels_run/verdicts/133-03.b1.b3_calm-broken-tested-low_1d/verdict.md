---
plan: 133-03.b1.b3_calm-broken-tested-low_1d
idea: 133-03.b1.b3_calm-broken-tested-low
fit: adapted
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (2250 of 2250; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar short return on forecast < 0 grid cases: 0.00375228; t of the mean, cases summed per day: 0.583634 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess short return on abs(forecast) > 0: -0.000261946, passed: False
- Counts: independent case-days: 225, cases: 453
- Decided by: The t lies between -2 and 2, which is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.584 (below 1), 225 cases (30 needed).
- Reading: Situation recomputed from prices (swing low = lowest low of 2 bars each side, confirmed before bar t, within the 90 bars before t; count of swing lows within 2 % of the nearest one at or above the close >= 3, short side) on active bars with 90 bars of history in their window, the detector's 'trending' slot used only if no such bar exists; cases are grid bars with forecast < 0 (calm left to the record's forecast), the coin's mean 5-bar return is its non-overlapping grid mean over all its windows, the mean is over cases with its t clustered by day (deviations summed per day), and the slope is per-case OLS.
- Size: unusual move +0.67 % (t 1.35, the cases of one day together: 374 days) per case over 5 bars, 0.059 of the coin's usual move (11.86 %); normal drift in its direction -0.44 %, total +0.23 %; 494 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.584 (below 1), 225 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b1.b3_calm-broken-tested-low_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b1.b3_calm-broken-tested-low_1d`
Measure: `measure.py`
