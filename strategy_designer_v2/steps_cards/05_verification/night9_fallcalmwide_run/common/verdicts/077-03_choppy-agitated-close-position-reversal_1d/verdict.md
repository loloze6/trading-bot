---
plan: 077-03_choppy-agitated-close-position-reversal_1d
idea: 077-03_choppy-agitated-close-position-reversal
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of next-day excess return on forecast: 0.000315842; slope t, clustered by day: 2.50293 (threshold: t >= 2 (with supporting check) confirms; t <= -2 rejects; between is inconclusive)
- Supporting check: mean next-day excess return in forecast direction, top third |forecast|: 0.00450118, passed: True
- Counts: in-position bars: 2575, distinct days: 1278, bars with non-zero forecast (regression cases): 2691, top-third bars: 858
- Decided by: The slope's t is 2 or more and the top-third mean directional excess return is above 0.
- Reading: In-position bars are bars with a non-zero postRebalance_current_allocation and a next-day return in the same window; the top third is the n//3 largest |forecast| among them; the slope is OLS with an intercept on non-zero-forecast bars, its t from day-clustered (sandwich, G/(G-1)*(n-1)/(n-2)) standard errors; the coin's mean daily return uses all its in-window close-to-close returns.
- Size: unusual move +0.34 % (t 2.22, the cases of one day together: 1061 days) per case over 1 bars, 0.076 of the coin's usual move (4.79 %); normal drift in its direction -0.01 %, total +0.33 %; 1852 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night9_fallcalmwide_run/plans/077-03_choppy-agitated-close-position-reversal_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmwide_run/common/backtests/077-03_choppy-agitated-close-position-reversal_1d`
Measure: `measure.py`
