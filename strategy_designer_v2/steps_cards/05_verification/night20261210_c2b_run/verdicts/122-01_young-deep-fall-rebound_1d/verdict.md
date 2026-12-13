---
plan: 122-01_young-deep-fall-rebound_1d
idea: 122-01_young-deep-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2790 of 2790; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 5-bar return: 0.00585045; t of the weighted mean, cases clustered by day: 0.733412 (threshold: confirm: positive with t >= 2 (and upper-minus-lower > 0); reject: negative with t <= -2)
- Supporting check: upper-half minus lower-half forecast mean excess return: 0.0151427, passed: True
- Counts: distinct case days: 200, cases: 538
- Decided by: The main t lies between -2 and 2 (or is undefined), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.733 (below 1), 200 cases (30 needed).
- Reading: Cases are bars at positions 0,5,10,... of each window with forecast > 0 and a 5-bar return inside the window, the coin's drift is its mean 5-bar return on that grid over all its windows, the t of the weighted mean uses per-day sums of weight x (excess - weighted mean) with a G/(G-1) correction, a day is the bar's UTC date, and the halves are the top and bottom n//2 cases by forecast (the middle case left out when odd), compared by unweighted mean excess.
- Size: unusual move -0.18 % (t -0.22, the cases of one day together: 155 days) per case over 5 bars, -0.008 of the coin's usual move (11.59 %); normal drift in its direction +0.44 %, total +0.26 %; 213 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.733 (below 1), 200 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-01_young-deep-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-01_young-deep-fall-rebound_1d`
Measure: `measure.py`
