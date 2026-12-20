---
plan: 134-01.g1.g1.g1.b1.b1.d1.d2_unrecovered-fall-after-slide_1d
idea: 134-01.g1.g1.g1.b1.b1.d1.d2_unrecovered-fall-after-slide
fit: exact
status: mismatch
---
Situation check: 84 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (109 of 109; 90 % needed).
- Decided by: Fewer than 90 % of the bars with a non-zero forecast are short bars of the plan's situation (a fall of 2+ usual daily moves two bars ago, not recovered by today's close)
- Reading: Situation computed from closes inside each window: a bar holds it when the daily return two bars earlier is at or below -2 times the 20-day standard deviation of daily returns (counting the fall day in that window or not) and its close is below that fall day's close; cases are the first bar with forecast < 0 per coin and window, then the next allowed 10 or more bars later, dropping cases without a 10-bar forward close in the window; the coin's mean 10-day return is from the non-overlapping grid of all its windows; the slope and mean t are clustered by UTC day; the plan's '30 independent cases' minimum is read as 30 such cases and treated as not observable.
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1.b1.d1.d2_unrecovered-fall-after-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1.b1.d1.d2_unrecovered-fall-after-slide_1d`
Measure: `measure.py`
