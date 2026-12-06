---
plan: 096-01_upper-shadow-against-swing-decline_1d
idea: 096-01_upper-shadow-against-swing-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2459 of 2459; 90 % needed).
Evidence:
- Main measure: mean unusual 3-day move of short signals in choppy calm, signed short: -0.0019541; t of the mean, cases of one day pooled: -0.531146 (threshold: confirm if t >= 2 with the check > 0; reject if t <= -2)
- Supporting check: mean unusual move of larger-forecast half minus smaller half: -0.00602216, passed: False
- Counts: distinct days with cases: 514, cases: 762
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.531 (below 1), 514 cases (30 needed).
- Reading: Cases are short bets (the forecast's size on the short side rising by 2 or more from its lowest level since the last bet, from 0 after a flat), the first per 3-bar grid cell of each window on a bar read choppy and calm; the halves are the cases sorted by |forecast| (then time), the middle case left out when the count is odd; the day-clustered t uses a D/(D-1) correction.
- Size: unusual move -0.20 % (t -0.53, the cases of one day together: 514 days) per case over 3 bars, -0.015 of the coin's usual move (8.16 %); normal drift in its direction -0.22 %, total -0.42 %; 762 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.531 (below 1), 514 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/096-01_upper-shadow-against-swing-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/096-01_upper-shadow-against-swing-decline_1d`
Measure: `measure.py`
