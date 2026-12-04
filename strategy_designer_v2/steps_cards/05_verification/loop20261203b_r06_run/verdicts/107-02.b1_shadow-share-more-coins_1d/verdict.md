---
plan: 107-02.b1_shadow-share-more-coins_1d
idea: 107-02.b1_shadow-share-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3266 of 3266; 90 % needed).
Evidence:
- Main measure: clustered-by-day OLS slope of 3-bar excess return on lower_wick_share post_pipeline_value: 0.00100312; slope t, day-clustered: 1.323 (threshold: confirm: slope t >= 2 with top-third mean excess > 0; reject: slope t <= -2)
- Supporting check: top-third forecast mean 3-bar excess return > 0: 7.11669e-05, passed: True
- Counts: independent days of cases in the regime: 480, cases: 1095
- Decided by: The slope's t is between -2 and 2.
- Reading: Situation = bars whose raw lower-shadow share (last_history_value, else from prices) is > 0, side long; slope t uses day-clustered (cases of a day summed) standard errors with G/(G-1) correction; the coin's mean 3-bar return is over all its grid cases in all windows; the top third is the round(n/3) cases with the largest forecast; the plan's 'fewer than 100 independent days' is treated as a minimum count giving 'not observable'.
- Size: unusual move -0.49 % (t -0.95, the cases of one day together: 602 days) per case over 3 bars, -0.053 of the coin's usual move (8.90 %); normal drift in its direction +0.46 %, total -0.03 %; 1010 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.323 (not below 1), 480 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/107-02.b1_shadow-share-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-02.b1_shadow-share-more-coins_1d`
Measure: `measure.py`
