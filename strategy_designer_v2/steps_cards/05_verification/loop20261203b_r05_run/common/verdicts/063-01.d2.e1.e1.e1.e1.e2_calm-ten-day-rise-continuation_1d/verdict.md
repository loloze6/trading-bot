---
plan: 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d
idea: 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3953 of 3953; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of next-10-bar return minus coin drift on the forecast: 0.00146389; OLS t of the slope: 1.92327 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; at least 100 grid cases with a non-zero forecast)
- Supporting check: none
- Counts: grid cases with a non-zero forecast: 375
- Decided by: The t of the slope (1.92) lies between -2 and 2 on 375 grid cases: the plan's inconclusive rule.
- Reading: The side is checked as the forecast's sign matching the sign of the raw scaled 10-day move (long after a rise, short after a fall, as the kept graded relation reads); a coin's normal drift is the mean of its 10-bar returns on every point of the non-overlapping grid of all its windows; the slope is an ordinary least-squares fit with an intercept on the pooled grid cases with a non-zero forecast, with its ordinary OLS t; the plan's 'fewer than 100 grid cases' is applied as the minimum count (not observable).
- Size: unusual move -0.45 % (t -0.50, the cases of one day together: 279 days) per case over 10 bars, -0.023 of the coin's usual move (14.98 %); normal drift in its direction +0.14 %, total -0.31 %; 426 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.923 (not below 1), 375 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/common/backtests/063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation_1d`
Measure: `measure.py`
