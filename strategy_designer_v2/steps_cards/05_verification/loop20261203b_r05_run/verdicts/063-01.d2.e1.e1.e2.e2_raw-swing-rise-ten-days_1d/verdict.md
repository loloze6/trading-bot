---
plan: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days_1d
idea: 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: OLS slope of the 10-bar unusual move on the case's forecast: 0.00310686; OLS slope t, cases of one day taken together: 1.71621 (threshold: slope > 0 with t >= 2 (confirm, with timing check); slope < 0 with t <= -2 (reject))
- Supporting check: mean unusual move bars 3-10 minus mean unusual move bars 0-3 (must be > 0): -0.00920054, passed: False
- Counts: cases: 326, distinct days: 219
- Decided by: The slope t lies between -2 and 2.
- Reading: A case is the first bet (forecast rise of >= 2 points from its lowest level since the last bet) in each 10-bar grid cell of a window, on a bar the record marks rising and calm, with close[t+10] in the window; drifts are the coin's mean non-overlapping 10-, 7- and 3-bar returns over all windows; the slope's t uses day-clustered (cases of one day summed) standard errors with a G/(G-1) correction.
- Size: unusual move +0.49 % (t 0.47, the cases of one day together: 219 days) per case over 10 bars, 0.007 of the coin's usual move (14.09 %); normal drift in its direction +1.66 %, total +2.15 %; 326 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.716 (not below 1), 326 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days_1d`
Measure: `measure.py`
