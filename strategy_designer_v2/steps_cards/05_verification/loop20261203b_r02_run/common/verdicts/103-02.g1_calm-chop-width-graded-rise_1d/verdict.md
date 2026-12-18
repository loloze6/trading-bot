---
plan: 103-02.g1_calm-chop-width-graded-rise_1d
idea: 103-02.g1_calm-chop-width-graded-rise
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2556 of 2556; 90 % needed).
Evidence:
- Main measure: pooled slope of excess 5-bar forward return on raw width (regime bars, non-overlapping grid): 0.0104994; slope t (day-clustered): 1.60118 (threshold: slope t >= 2 confirms (with widest-minus-narrowest fifth > 0); t <= -2 rejects; between is inconclusive)
- Supporting check: mean excess 5-bar return, widest fifth minus narrowest fifth: 0.0203836, passed: True
- Counts: non-overlapping cases: 1091, distinct days: 364
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation for the check is a raw width above 0 on the long side (the regime is left to code); widths missing from the record are recomputed from prices as range over its 20-bar mean (today included) minus 1; the coin's mean 5-bar return uses the non-overlapping grid of all its bars in all windows; the slope's t uses OLS with standard errors clustered by calendar day (UTC) without small-sample correction; the widest/narrowest fifths are cases with width at or above the 80th / at or below the 20th percentile; the plan's minimum of 100 cases on 60 days is treated as a minimum count, so missing it gives 'not observable'.
- Size: unusual move -0.16 % (t -0.30, the cases of one day together: 534 days) per case over 5 bars, -0.015 of the coin's usual move (11.90 %); normal drift in its direction +0.56 %, total +0.40 %; 929 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.601 (not below 1), 1091 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1_calm-chop-width-graded-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/103-02.g1_calm-chop-width-graded-rise_1d`
Measure: `measure.py`
