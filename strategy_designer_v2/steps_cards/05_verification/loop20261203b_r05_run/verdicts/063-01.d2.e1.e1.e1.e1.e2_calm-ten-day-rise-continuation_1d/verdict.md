---
plan: 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d
idea: 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3006 of 3006; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of next-10-bar return minus coin drift on the forecast: 0.00217982; OLS t of the slope: 2.46568 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; at least 100 grid cases with a non-zero forecast)
- Supporting check: none
- Counts: grid cases with a non-zero forecast: 287
- Decided by: The slope is positive (0.00218) with t = 2.47 >= 2 on 287 grid cases: the plan's confirm rule.
- Reading: The side is checked as the forecast's sign matching the sign of the raw scaled 10-day move (long after a rise, short after a fall, as the kept graded relation reads); a coin's normal drift is the mean of its 10-bar returns on every point of the non-overlapping grid of all its windows; the slope is an ordinary least-squares fit with an intercept on the pooled grid cases with a non-zero forecast, with its ordinary OLS t; the plan's 'fewer than 100 grid cases' is applied as the minimum count (not observable).
- Size: unusual move +0.39 % (t 0.43, the cases of one day together: 234 days) per case over 10 bars, 0.033 of the coin's usual move (14.09 %); normal drift in its direction +0.14 %, total +0.54 %; 318 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001117 on the check half (2022 onward) against +0.00218 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d`
Measure: `measure.py`
