---
plan: 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound_1d
idea: 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1341 of 1341; 90 % needed).
Evidence:
- Main measure: slope t of next-day excess return on forecast, regime bars with forecast > 0, clustered by day: 0.108664; slope t (day-clustered OLS): 0.108664 (threshold: t >= 2 confirms (with positive mean excess); t <= -2 rejects)
- Supporting check: mean next-day excess return over cases with forecast > 0: 0.00300731, passed: True
- Counts: cases with forecast > 0: 1324, distinct days: 555
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.109 (below 1), 1324 cases (30 needed).
- Reading: The minimum is read as at least 100 cases (regime bars with forecast > 0 and a next-day return in the same window) and at least 50 distinct days; the slope's t uses OLS with an intercept and day-clustered standard errors (residual-weighted deviations summed per day, G/(G-1) correction), and the excess return subtracts the coin's mean next-day return over all its windows.
- Size: unusual move +0.40 % (t 1.17, the cases of one day together: 300 days) per case over 1 bars, 0.079 of the coin's usual move (5.20 %); normal drift in its direction +0.09 %, total +0.50 %; 617 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.109 (below 1), 1324 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound_1d`
Measure: `measure.py`
