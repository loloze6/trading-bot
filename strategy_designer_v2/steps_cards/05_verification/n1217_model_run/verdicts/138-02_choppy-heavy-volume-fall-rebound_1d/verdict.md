---
plan: 138-02_choppy-heavy-volume-fall-rebound_1d
idea: 138-02_choppy-heavy-volume-fall-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: slope of excess 2-bar return on forecast: 0.00124205; day-clustered t: 3.83357 (threshold: confirm: slope > 0 with t >= 2 and top-minus-bottom third > 0; reject: slope < 0 with t <= -2)
- Supporting check: top-minus-bottom third mean excess 2-bar return (Welch t = 3.708): 0.013013, passed: True
- Counts: cases: 2605, cases on distinct days: 1360
- Decided by: The slope is positive with t >= 2 and the top-minus-bottom-third difference is above 0.
- Reading: Situation = close-to-close 1-day return below 0 recomputed inside each window, expected side long; active bars whose 1-day return cannot be computed (a window's first bar) are left out of the agreement; a case is the first nonzero-forecast bar of each non-overlapping 2-bar grid cell (positions 0,2,4,... of each window), its value is post_pipeline_value; the coin's mean 2-bar return uses the same grid over all its windows; the slope's t is OLS with day-clustered (CR1) standard errors; thirds are by rank of the forecast (bottom and top floor(n/3) cases, ties broken by time); the minimum count is 100 distinct case days.
- Size: unusual move +0.37 % (t 1.64, the cases of one day together: 1183 days) per case over 2 bars, 0.051 of the coin's usual move (7.40 %); normal drift in its direction +0.32 %, total +0.69 %; 2128 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0008794 on the check half (2022 onward) against +0.001242 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-02_choppy-heavy-volume-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-02_choppy-heavy-volume-fall-rebound_1d`
Measure: `measure.py`
