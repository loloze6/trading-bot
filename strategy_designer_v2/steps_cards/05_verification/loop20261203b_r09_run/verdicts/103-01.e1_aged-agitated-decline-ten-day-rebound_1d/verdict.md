---
plan: 103-01.e1_aged-agitated-decline-ten-day-rebound_1d
idea: 103-01.e1_aged-agitated-decline-ten-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1592 of 1592; 90 % needed).
Evidence:
- Main measure: older-half minus younger-half mean 10-day excess return (split at median stretch age): 0.00522351; Welch t: 0.292362 (threshold: difference > 0 with Welch t >= 2 to confirm; difference < 0 with Welch t <= -2 to reject)
- Supporting check: older half's mean 10-day excess return above 0: 0.0143045, passed: True
- Counts: grid cases: 147, older-half grid cases: 73, younger-half grid cases: 74
- Decided by: Inconclusive: the Welch t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.292 (below 1), 73 cases (30 needed).
- Reading: The situation is taken as a recorded stretch_age raw value >= 1 with a positive forecast; cases are regime bars (regime_trend 'falling' and regime_agitation 'agitated') with forecast > 0 at grid positions 0, 10, 20, ... of each window with a 10-bar return inside the window; the coin's mean 10-day return is the mean over all grid points of all its windows; the older half is age strictly above the median of the cases' ages, the younger half age at or below it.
- Size: unusual move +0.29 % (t 0.16, the cases of one day together: 52 days) per case over 10 bars, 0.049 of the coin's usual move (11.53 %); normal drift in its direction +0.02 %, total +0.31 %; 66 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.292 (below 1), 73 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/103-01.e1_aged-agitated-decline-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/103-01.e1_aged-agitated-decline-ten-day-rebound_1d`
Measure: `measure.py`
