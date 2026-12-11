---
plan: 122-01_falling-market-weakness-continues_1d
idea: 122-01_falling-market-weakness-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (8523 of 8523; 90 % needed).
Evidence:
- Main measure: slope t of next-10-bar excess return (over holding) regressed on forecast, short-forecast grid bars: 0.000167656; OLS slope t: 0.185689 (threshold: confirm: t >= 2 with the supporting check passing; reject: t <= -2; otherwise inconclusive)
- Supporting check: forecast-weighted mean excess 10-bar return, short direction: 0.00430472, passed: True
- Counts: independent grid cases with a forecast below 0: 818
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.186 (below 1), 818 cases (30 needed).
- Reading: The situation check counts an active bar as agreeing when its forecast is below 0 and its raw 20-bar return (last_history_value, recomputed from closes where missing) is below 0; holding is the mean of the coin's non-overlapping 10-bar grid returns over all its windows; the supporting check weights each case by the forecast's absolute value and takes the excess return with its sign flipped (short direction); the plan's minimum of 30 cases is applied as 'not observable' when it is not reached.
- Size: unusual move +0.59 % (t 0.85, the cases of one day together: 507 days) per case over 10 bars, 0.033 of the coin's usual move (17.95 %); normal drift in its direction -1.57 %, total -0.98 %; 989 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.186 (below 1), 818 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/122-01_falling-market-weakness-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/122-01_falling-market-weakness-continues_1d`
Measure: `measure.py`
