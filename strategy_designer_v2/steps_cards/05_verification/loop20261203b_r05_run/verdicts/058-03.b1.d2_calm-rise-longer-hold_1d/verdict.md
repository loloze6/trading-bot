---
plan: 058-03.b1.d2_calm-rise-longer-hold_1d
idea: 058-03.b1.d2_calm-rise-longer-hold
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1759 of 1759; 90 % needed).
Evidence:
- Main measure: cluster-by-date t of the slope of excess 15-bar return on forecast (rising calm grid): 0.00541632; slope t, date-clustered: 1.89491 (threshold: confirm if t >= 2 (with top-minus-bottom third > 0); reject if t <= -2)
- Supporting check: mean excess 15-bar return, top third by forecast minus bottom third (zeros included): 0.0572902, passed: True
- Counts: in-regime grid cases with a forecast above 0: 122, distinct dates of those cases: 69, in-regime grid cases (all): 195, distinct dates (all in-regime cases): 93
- Decided by: The slope's t is between -2 and 2.
- Reading: Grid = rows 0,15,30,... of each window with a full 15-bar forward return; the coin's mean is the mean of all its grid 15-bar returns over all windows; same-date cases are combined by summing their score contributions per date (date-clustered sandwich SE with G/(G-1)); thirds are the floor(n/3) lowest and highest cases by forecast, ties broken by date then coin; the plan's 'fewer than 100 cases / 30 dates' rule is treated as the minimum count giving 'not observable'.
- Size: unusual move +0.15 % (t 0.09, the cases of one day together: 140 days) per case over 15 bars, -0.008 of the coin's usual move (17.86 %); normal drift in its direction +2.60 %, total +2.75 %; 180 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.895 (not below 1), 69 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/058-03.b1.d2_calm-rise-longer-hold_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/058-03.b1.d2_calm-rise-longer-hold_1d`
Measure: `measure.py`
