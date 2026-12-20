---
plan: 135-02.b1_two-day-rise-reversal-more-coins_1d
idea: 135-02.b1_two-day-rise-reversal-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (826 of 826; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on |forecast|, on grid bars with forecast < 0: -0.00469317; OLS slope t: -2.50135 (threshold: confirm: slope t <= -2 with mean excess < 0 on >= 30 cases; reject: slope t >= +2)
- Supporting check: mean excess 10-bar return below 0: -0.0251738, passed: True
- Counts: independent cases: 93
- Decided by: The slope's t (-2.50) is -2 or less and the mean excess return is below 0, on 93 cases.
- Reading: Cases are the grid bars (positions 0, 10, 20, ... of each window) with forecast < 0 and a 10-bar forward return inside the window; holding is the coin's mean 10-bar return over the same grid of all its windows; the regime filter is left to the forecast, which is already 0 outside choppy agitated bars; the situation check treats a positive raw component (or, where unrecorded, a positive two-day return) as the two-day rise, expected short.
- Size: unusual move +1.16 % (t 0.95, the cases of one day together: 145 days) per case over 10 bars, 0.067 of the coin's usual move (16.61 %); normal drift in its direction -0.95 %, total +0.21 %; 190 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (65 cases, None days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/135-02.b1_two-day-rise-reversal-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-02.b1_two-day-rise-reversal-more-coins_1d`
Measure: `measure.py`
