---
plan: 102-02_pullback-share-toward-mean_1d
idea: 102-02_pullback-share-toward-mean
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2975 of 2975; 90 % needed).
Evidence:
- Main measure: OLS slope of coin-demeaned 5-day return on forecast, pooled, in-regime grid cases: -0.00120536; OLS slope t: -1.58719 (threshold: slope t >= 2 confirms (with supporting check), t <= -2 rejects, at least 30 grid cases)
- Supporting check: top third minus bottom third mean excess return, positive-forecast cases: -0.00462285, passed: False
- Counts: grid cases: 654, cases with positive forecast: 571
- Decided by: The slope t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -1.587 (below 1), 571 cases (30 needed).
- Reading: The coin's mean 5-day return is taken over all its non-overlapping grid cases in all windows (every regime), the regressor is the recorded forecast including zeros, thirds are floor(n/3) cases at each end of the positive-forecast cases sorted by forecast, and fewer than 30 grid cases is reported as not observable.
- Size: unusual move +0.05 % (t 0.06, the cases of one day together: 306 days) per case over 5 bars, 0.003 of the coin's usual move (11.55 %); normal drift in its direction +0.81 %, total +0.86 %; 433 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.587 (below 1), 571 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/102-02_pullback-share-toward-mean_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/102-02_pullback-share-toward-mean_1d`
Measure: `measure.py`
