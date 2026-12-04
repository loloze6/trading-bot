---
plan: 107-02_shadow-share-of-range-rise_1d
idea: 107-02_shadow-share-of-range-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3266 of 3266; 90 % needed).
Evidence:
- Main measure: t of the slope of excess 3-bar return on forecast, regime grid cases: 1.96918; OLS slope t: 1.96918 (threshold: confirm if slope t >= 2 (with top-minus-bottom third > 0); reject if slope t <= -2)
- Supporting check: top-third minus bottom-third mean excess 3-bar return: 0.0105941, passed: True
- Counts: grid cases in the regime, across all coins: 1095
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0, 3, 6, ... of each window) with rising trend and agitated agitation, a non-missing forecast (zero included) and a full 3-bar forward return in the window; thirds are cut by a stable sort on forecast into three near-equal groups by count; the situation is a lower-shadow share above 0 on the long side; the plan's minimum of 100 cases, when unmet, is reported as not observable.
- Size: unusual move -0.49 % (t -0.95, the cases of one day together: 602 days) per case over 3 bars, -0.053 of the coin's usual move (8.90 %); normal drift in its direction +0.46 %, total -0.03 %; 1010 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.969 (not below 1), 1095 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/107-02_shadow-share-of-range-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/107-02_shadow-share-of-range-rise_1d`
Measure: `measure.py`
