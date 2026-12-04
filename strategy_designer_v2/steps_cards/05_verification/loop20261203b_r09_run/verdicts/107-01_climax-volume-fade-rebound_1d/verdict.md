---
plan: 107-01_climax-volume-fade-rebound_1d
idea: 107-01_climax-volume-fade-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (353 of 353; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move per case (return minus coin's normal 5-bar drift): -0.00431278; t of the mean, cases of a day taken together: -0.351908 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual move on forecast at signal bar: -0.0020921, passed: False
- Counts: independent case-days: 87, cases: 105, active bars: 353
- Decided by: The t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.352 (below 1), 87 cases (30 needed).
- Reading: A case is the first bet bar (long forecast rise >= 2 points from its lowest level since the last bet) in each 5-bar grid cell counted from each window's first row, drift is the coin's mean non-overlapping 5-bar return over all its windows, the day-clustered t uses a G/(G-1) correction, and the plan's 'fewer than 30 independent case-days' minimum is applied as 'not observable'.
- Size: unusual move -0.43 % (t -0.35, the cases of one day together: 87 days) per case over 5 bars, -0.038 of the coin's usual move (11.13 %); normal drift in its direction +0.35 %, total -0.08 %; 105 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.352 (below 1), 87 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/107-01_climax-volume-fade-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/107-01_climax-volume-fade-rebound_1d`
Measure: `measure.py`
