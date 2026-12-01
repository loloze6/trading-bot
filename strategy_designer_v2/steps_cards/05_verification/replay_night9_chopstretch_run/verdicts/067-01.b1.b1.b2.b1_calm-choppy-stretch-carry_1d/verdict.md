---
plan: 067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d
idea: 067-01.b1.b1.b2.b1_calm-choppy-stretch-carry
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4208 of 4208; 90 % needed).
Evidence:
- Main measure: slope of the drift-adjusted 10-bar forward return on the forecast: 0.000814221; OLS slope t, clustered by day: 1.11582 (threshold: confirm: slope > 0 with t >= 2 and both sides carry; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: carry on both sides (smaller of long mean and sign-flipped short mean of drift-adjusted return): 0.00466871, passed: True
- Counts: grid cases with a nonzero forecast: 412, long cases: 217, short cases: 195, days: 132
- Decided by: The slope has |t| < 2.
- Reading: Grid = bars 0,10,20,... of each window with the 10-bar return inside the window; the coin's mean 10-bar return is the mean over that grid in all its windows; the slope is OLS with intercept and its t uses standard errors clustered by UTC day (with the usual G/(G-1)*(n-1)/(n-2) correction); each side's carry is its mean drift-adjusted return (sign-flipped for shorts) above 0; too few cases gives 'not observable'.
- Size: unusual move +1.06 % (t 1.38, the cases of one day together: 321 days) per case over 10 bars, 0.057 of the coin's usual move (15.50 %); normal drift in its direction +0.14 %, total +1.20 %; 494 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.116 (not below 1), 195 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopstretch_run/plans/067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopstretch_run/backtests/067-01.b1.b1.b2.b1_calm-choppy-stretch-carry_1d`
Measure: `measure.py`
