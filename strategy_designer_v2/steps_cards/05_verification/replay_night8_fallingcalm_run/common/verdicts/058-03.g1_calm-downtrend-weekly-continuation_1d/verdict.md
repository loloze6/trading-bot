---
plan: 058-03.g1_calm-downtrend-weekly-continuation_1d
idea: 058-03.g1_calm-downtrend-weekly-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (9181 of 9181; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (next 5-bar return minus the coin's mean 5-bar return), on the non-overlapping 5-bar grid: 0.00689957; t of the mean, cases of one day taken together: 1.15832 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 50 distinct days)
- Supporting check: none
- Counts: distinct days: 363, cases: 1790
- Decided by: The t is between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are the grid bars (positions 0, 5, 10, ... of each window) with a non-zero forecast and a next 5-bar close inside the window. The drift is the coin's mean 5-bar return on those same grids over all its windows. The t uses a day-clustered standard error (deviations summed per UTC day, with a G/(G-1) correction). Fewer than 50 distinct days is read as the plan's minimum count, so the status is 'not observable'.
- Size: unusual move +0.80 % (t 1.93, the cases of one day together: 749 days) per case over 5 bars, 0.067 of the coin's usual move (11.28 %); normal drift in its direction +0.01 %, total +0.82 %; 1778 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.158 (not below 1), 1790 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_fallingcalm_run/plans/058-03.g1_calm-downtrend-weekly-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_fallingcalm_run/common/backtests/058-03.g1_calm-downtrend-weekly-continuation_1d`
Measure: `measure.py`
