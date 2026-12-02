---
plan: 067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d
idea: 067-01.b1.b1.b2.b1_calm-choppy-stretch-carry
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4231 of 4231; 90 % needed).
Evidence:
- Main measure: slope of the drift-adjusted 10-bar forward return on the forecast: 0.00096486; OLS slope t, clustered by day: 1.12621 (threshold: confirm: slope > 0 with t >= 2 and both sides carry; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: carry on both sides (smaller of long mean and sign-flipped short mean of drift-adjusted return): 0.0120675, passed: True
- Counts: grid cases with a nonzero forecast: 403, long cases: 214, short cases: 189, days: 154
- Decided by: The slope has |t| < 2.
- Reading: Grid = bars 0,10,20,... of each window with the 10-bar return inside the window; the coin's mean 10-bar return is the mean over that grid in all its windows; the slope is OLS with intercept and its t uses standard errors clustered by UTC day (with the usual G/(G-1)*(n-1)/(n-2) correction); each side's carry is its mean drift-adjusted return (sign-flipped for shorts) above 0; too few cases gives 'not observable'.
- Size: unusual move +1.60 % (t 1.97, the cases of one day together: 339 days) per case over 10 bars, 0.094 of the coin's usual move (14.98 %); normal drift in its direction +0.06 %, total +1.66 %; 497 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.126 (not below 1), 189 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/common/backtests/067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d`
Measure: `measure.py`
