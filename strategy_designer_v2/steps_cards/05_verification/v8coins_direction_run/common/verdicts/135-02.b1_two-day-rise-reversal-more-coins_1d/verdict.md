---
plan: 135-02.b1_two-day-rise-reversal-more-coins_1d
idea: 135-02.b1_two-day-rise-reversal-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1544 of 1544; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on |forecast|, on grid bars with forecast < 0: -0.00200214; OLS slope t: -1.40881 (threshold: confirm: slope t <= -2 with mean excess < 0 on >= 30 cases; reject: slope t >= +2)
- Supporting check: mean excess 10-bar return below 0: -0.0257367, passed: True
- Counts: independent cases: 186
- Decided by: The slope's t (-1.41) lies between -2 and +2.
- Reading: Cases are the grid bars (positions 0, 10, 20, ... of each window) with forecast < 0 and a 10-bar forward return inside the window; holding is the coin's mean 10-bar return over the same grid of all its windows; the regime filter is left to the forecast, which is already 0 outside choppy agitated bars; the situation check treats a positive raw component (or, where unrecorded, a positive two-day return) as the two-day rise, expected short.
- Size: unusual move +0.87 % (t 0.86, the cases of one day together: 229 days) per case over 10 bars, 0.046 of the coin's usual move (16.68 %); normal drift in its direction -1.16 %, total -0.29 %; 360 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.409 (not below 1), 186 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/135-02.b1_two-day-rise-reversal-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/common/backtests/135-02.b1_two-day-rise-reversal-more-coins_1d`
Measure: `measure.py`
