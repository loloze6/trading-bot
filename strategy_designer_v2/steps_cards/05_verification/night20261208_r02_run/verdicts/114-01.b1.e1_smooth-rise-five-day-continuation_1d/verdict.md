---
plan: 114-01.b1.e1_smooth-rise-five-day-continuation_1d
idea: 114-01.b1.e1_smooth-rise-five-day-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of next-5-bar return (minus coin mean 5-bar return) on forecast: 0.00103002; slope t, cases of one day clustered: 2.56041 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean demeaned next-5-bar return on grid cases with forecast > 0 is above 0: 0.00465352, passed: True
- Counts: grid cases with forecast > 0: 3082, distinct days of grid cases with forecast > 0: 664, grid cases (all): 6386, distinct days (all grid cases): 807
- Decided by: The slope's t is 2 or more and the supporting check passes.
- Reading: Grid = rows 0,5,10,... of each window with a full 5-bar return inside it; the coin mean is the mean of its grid 5-bar returns over all its windows; the slope comes from OLS with an intercept on all grid cases (forecast 0 included), with its t from day-clustered standard errors (G/(G-1) correction); the plan's minimum counts, if not met, give 'not observable'.
- Size: unusual move +1.07 % (t 2.08, the cases of one day together: 1057 days) per case over 5 bars, 0.065 of the coin's usual move (12.08 %); normal drift in its direction +0.87 %, total +1.94 %; 1958 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0007844 on the check half (2022 onward) against +0.00103 on every window
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.e1_smooth-rise-five-day-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.e1_smooth-rise-five-day-continuation_1d`
Measure: `measure.py`
