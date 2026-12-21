---
plan: 134-02.b1_agitated-deep-fall-next-day-rise_1d
idea: 134-02.b1_agitated-deep-fall-next-day-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (4526 of 4526; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast: 0.000168472; slope t, cases of one day summed: 1.14663 (threshold: confirm if slope t >= 2 and mean excess return > 0; reject if slope t <= -2; otherwise inconclusive; at least 150 cases on at least 80 distinct days)
- Supporting check: mean excess next-day return over cases: 0.000962735, passed: True
- Counts: cases: 4479, distinct days: 1683
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2.
- Reading: Cases are bars with regime_agitation == 'agitated' and forecast > 0 and a next-day return inside the same window; the coin's mean daily return is over all its in-window close-to-close returns; 'cases of the same day summed into one observation' is read as an OLS slope (with intercept) of excess return on forecast whose standard error sums the score (centred forecast x residual) per UTC day (day-clustered, G/(G-1) correction); the supporting check is the plain mean over all cases.
- Size: unusual move +0.13 % (t 0.71, the cases of one day together: 1173 days) per case over 1 bars, 0.030 of the coin's usual move (5.25 %); normal drift in its direction +0.13 %, total +0.26 %; 2695 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.147 (not below 1), 4479 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-02.b1_agitated-deep-fall-next-day-rise_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-02.b1_agitated-deep-fall-next-day-rise_1d`
Measure: `measure.py`
