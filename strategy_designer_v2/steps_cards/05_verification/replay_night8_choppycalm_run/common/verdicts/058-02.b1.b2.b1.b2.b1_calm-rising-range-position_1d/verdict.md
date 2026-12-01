---
plan: 058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d
idea: 058-02.b1.b2.b1.b2.b1_calm-rising-range-position
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3954 of 3954; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (10-bar return - coin's mean 10-bar return), day-summed, on the 10-bar grid: 0.0397549; t of the mean (day-summed): 1.22986 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive; minimum 100 grid cases on 50 distinct days)
- Supporting check: none
- Counts: grid cases: 375, distinct days: 136
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan rules inconclusive.
- Reading: Cases are grid bars (positions 0, 10, 20, ... of each window, with the 10-bar return inside the window) with a nonzero forecast; the coin's mean 10-bar return is the mean over that same grid across all its windows; the mean and its ordinary t are taken over the day-summed values; a count below the plan's minimum is reported as 'not observable' per the workflow.
- Size: unusual move -0.08 % (t -0.09, the cases of one day together: 274 days) per case over 10 bars, -0.003 of the coin's usual move (14.98 %); normal drift in its direction +0.27 %, total +0.19 %; 437 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.230 (not below 1), 375 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d`
Measure: `measure.py`
