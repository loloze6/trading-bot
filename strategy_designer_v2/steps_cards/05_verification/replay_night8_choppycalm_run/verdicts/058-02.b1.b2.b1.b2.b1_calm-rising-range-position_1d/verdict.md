---
plan: 058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d
idea: 058-02.b1.b2.b1.b2.b1_calm-rising-range-position
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (4056 of 4056; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (10-bar return - coin's mean 10-bar return), day-summed, on the 10-bar grid: 0.0919609; t of the mean (day-summed): 2.18124 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive; minimum 100 grid cases on 50 distinct days)
- Supporting check: none
- Counts: grid cases: 387, distinct days: 120
- Decided by: The mean is positive with t >= 2: excess 10-day returns follow the side and size of the range position.
- Reading: Cases are grid bars (positions 0, 10, 20, ... of each window, with the 10-bar return inside the window) with a nonzero forecast; the coin's mean 10-bar return is the mean over that same grid across all its windows; the mean and its ordinary t are taken over the day-summed values; a count below the plan's minimum is reported as 'not observable' per the workflow.
- Size: unusual move +1.65 % (t 1.86, the cases of one day together: 281 days) per case over 10 bars, 0.098 of the coin's usual move (15.50 %); normal drift in its direction +0.13 %, total +1.78 %; 454 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.07978 on the check folds against +0.09196 on every fold
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2.b1_calm-rising-range-position_1d`
Measure: `measure.py`
