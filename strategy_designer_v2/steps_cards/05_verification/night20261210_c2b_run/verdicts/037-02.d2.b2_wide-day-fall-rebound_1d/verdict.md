---
plan: 037-02.d2.b2_wide-day-fall-rebound_1d
idea: 037-02.d2.b2_wide-day-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (day-clustered): 0.000125864; day-clustered OLS slope t: 0.46316 (threshold: slope t >= 2 confirms (with positive weighted mean); slope t <= -2 rejects)
- Supporting check: forecast-weighted mean next-day excess return: 0.00343054, passed: True
- Counts: case bars: 1379, distinct days: 627
- Decided by: Inconclusive rule met: the slope's t (0.46) is between -2 and 2 and the weighted mean's t is above -2. No effect (common/verdicts.md): t in the idea's direction +0.463 (below 1), 1379 cases (30 needed).
- Reading: Situation = raw component > 0 (a down day) with forecast > 0; case bars = forecast > 0 with regime_trend 'falling' and regime_agitation 'agitated' and a next-day close in the same window; excess = next-day return minus the coin's mean 1-day return over all its windows; slope t uses CR1 day-clustered OLS SEs, and the weighted mean's t uses day-summed weighted deviations with a G/(G-1) correction; the plan's 'fewer cases -> inconclusive' is reported as 'not observable' per the workflow.
- Size: unusual move +0.26 % (t 0.95, the cases of one day together: 416 days) per case over 1 bars, 0.049 of the coin's usual move (5.08 %); normal drift in its direction +0.07 %, total +0.34 %; 849 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.463 (below 1), 1379 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/037-02.d2.b2_wide-day-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/037-02.d2.b2_wide-day-fall-rebound_1d`
Measure: `measure.py`
