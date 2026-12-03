---
plan: 038-01_rising-market-scaled-rally-continuation_1d
idea: 038-01_rising-market-scaled-rally-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (3266 of 3266; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar forward return on forecast (rising-regime grid bars): 0.00128245; OLS slope t: 4.17542 (threshold: confirm: slope > 0 with t >= 2 (and mean strength > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean strength (unusual move / usual 3-bar move) of long cases: -0.00187814, passed: False
- Counts: grid cases with forecast > 0 (pooled): 1057, grid cases in rising regime (all, incl. forecast 0): 2059, supporting cases (bets): 1142
- Decided by: The slope is positive with t >= 2 but the mean unusual move of the cases is not above 0.
- Reading: The rising profile is read as regime_trend == 'rising' on the grid bar, the excess is the forward return minus the coin's mean non-overlapping 3-bar grid return over all windows, the slope's t is the OLS t with intercept, the supporting cases are the workflow's bets (forecast rise >= 2, first per 3-bar grid cell) on all bars without a regime filter, and the plan's minimum of 100 grid cases with forecast > 0 counts rising-regime grid bars with forecast > 0 and yields 'not observable' when unmet.
- Size: unusual move -0.01 % (t -0.03, the cases of one day together: 652 days) per case over 3 bars, -0.002 of the coin's usual move (7.96 %); normal drift in its direction +0.35 %, total +0.34 %; 1142 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +4.175 (not below 1), 1057 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/038-01_rising-market-scaled-rally-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/backtests/038-01_rising-market-scaled-rally-continuation_1d`
Measure: `measure.py`
