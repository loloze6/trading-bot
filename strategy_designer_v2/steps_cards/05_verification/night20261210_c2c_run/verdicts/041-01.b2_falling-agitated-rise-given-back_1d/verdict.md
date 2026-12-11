---
plan: 041-01.b2_falling-agitated-rise-given-back_1d
idea: 041-01.b2_falling-agitated-rise-given-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean next-day short-direction excess return: 0.000453703; t of the weighted mean, cases of one day summed: 0.189848 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: mean excess of |forecast| above median minus below median: 0.00498029, passed: True
- Counts: rise bars in the regime: 1292, days: 541, bars with forecast below 0 (any regime): 1298
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.190 (below 1), 541 cases (30 needed).
- Reading: Cases are the bars with forecast below 0 that lie in the falling agitated regime by the record's regime_trend/regime_agitation columns, with a next close in the same window; the coin's mean daily return is the mean of all its in-window close-to-close returns over every window; the weighted mean's t sums the weighted deviations per UTC day (clustered standard error with a K/(K-1) factor); the median split of |forecast| leaves out bars equal to the median and uses unweighted means; the minimum of 50 counts these cases.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 409 days) per case over 1 bars, 0.001 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.10 %; 860 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.190 (below 1), 541 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/041-01.b2_falling-agitated-rise-given-back_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/041-01.b2_falling-agitated-rise-given-back_1d`
Measure: `measure.py`
