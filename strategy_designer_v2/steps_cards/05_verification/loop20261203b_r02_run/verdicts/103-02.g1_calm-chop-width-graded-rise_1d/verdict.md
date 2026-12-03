---
plan: 103-02.g1_calm-chop-width-graded-rise_1d
idea: 103-02.g1_calm-chop-width-graded-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: pooled slope of excess 5-bar forward return on raw width (regime bars, non-overlapping grid): 0.0174796; slope t (day-clustered): 2.33725 (threshold: slope t >= 2 confirms (with widest-minus-narrowest fifth > 0); t <= -2 rejects; between is inconclusive)
- Supporting check: mean excess 5-bar return, widest fifth minus narrowest fifth: 0.0253726, passed: True
- Counts: non-overlapping cases: 537, distinct days: 257
- Decided by: The slope's t is 2 or more and the widest-minus-narrowest difference is above 0 (confirm rule).
- Reading: Situation for the check is a raw width above 0 on the long side (the regime is left to code); widths missing from the record are recomputed from prices as range over its 20-bar mean (today included) minus 1; the coin's mean 5-bar return uses the non-overlapping grid of all its bars in all windows; the slope's t uses OLS with standard errors clustered by calendar day (UTC) without small-sample correction; the widest/narrowest fifths are cases with width at or above the 80th / at or below the 20th percentile; the plan's minimum of 100 cases on 60 days is treated as a minimum count, so missing it gives 'not observable'.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0146 on the check half (2022 onward) against +0.01748 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1_calm-chop-width-graded-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1_calm-chop-width-graded-rise_1d`
Measure: `measure.py`
