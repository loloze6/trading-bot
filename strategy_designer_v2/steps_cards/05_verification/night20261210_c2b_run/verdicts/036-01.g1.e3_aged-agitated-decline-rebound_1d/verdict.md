---
plan: 036-01.g1.e3_aged-agitated-decline-rebound_1d
idea: 036-01.g1.e3_aged-agitated-decline-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1886 of 1886; 90 % needed).
Evidence:
- Main measure: t of the slope of 5-day excess return on days in the regime (pooled OLS): 0.129798; OLS slope t (slope 2.02543e-05 per day, 362 cases): 0.129798 (threshold: confirm t >= 2 with >= 100 cases and supporting check passed; reject t <= -2 with >= 100 cases)
- Supporting check: mean 5-day excess return of upper half of days-in-regime above 0: 0.0057063, passed: True
- Counts: cases on the grid in the regime: 362, upper-half cases: 176
- Decided by: The slope's t is between -2 and 2 with at least 100 cases. No effect (common/verdicts.md): t in the idea's direction +0.130 (below 1), 176 cases (30 needed).
- Reading: Situation bars are those where the component's raw value (days in the falling agitated stretch minus 19) is recorded and >= 1, on the long side; cases are grid bars (positions 0,5,10,... per window) with regime_trend 'falling', regime_agitation 'agitated', forecast > 0, a 5-bar return inside the window and a recorded raw value; the coin's mean 5-day return uses the same grid over all its bars and windows; the slope's t is the OLS t of excess return on raw value; the upper half is cases with raw value strictly above the pooled median; fewer than 100 cases gives 'not observable'.
- Size: unusual move +0.02 % (t 0.02, the cases of one day together: 83 days) per case over 5 bars, 0.012 of the coin's usual move (10.30 %); normal drift in its direction +0.21 %, total +0.24 %; 99 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.130 (below 1), 176 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/036-01.g1.e3_aged-agitated-decline-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/036-01.g1.e3_aged-agitated-decline-rebound_1d`
Measure: `measure.py`
