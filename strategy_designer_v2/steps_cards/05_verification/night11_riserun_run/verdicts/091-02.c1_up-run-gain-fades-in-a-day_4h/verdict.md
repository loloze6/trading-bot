---
plan: 091-02.c1_up-run-gain-fades-in-a-day_4h
idea: 091-02.c1_up-run-gain-fades-in-a-day
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 6-bar excess return on |forecast|: 5.47641e-05; day-clustered slope t: 0.364345 (threshold: confirm if slope t <= -2 with mean excess < 0; reject if slope t >= +2; else inconclusive)
- Supporting check: mean 6-bar excess return over cases below zero: -0.00313975, passed: True
- Counts: grid cases: 3749, days: 1461, active bars: 23199
- Decided by: Slope t lies between -2 and +2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.364 (below 1), 3749 cases (30 needed).
- Reading: Cases are the grid bars (positions 0, 6, 12, ... of each window, with a full 6-bar return inside the window) with forecast < 0, the drift is the coin's mean grid 6-bar return over all its windows, the slope t is an OLS slope of excess return on |forecast| with an intercept and a day-clustered (UTC date, CR1) standard error, and the plan's 100-case minimum is applied as 'not observable'; the falling profile in the check is recomputed from 360-bar closes where possible, else from the regime.
- Size: unusual move +0.16 % (t 1.55, the cases of one day together: 2131 days) per case over 6 bars, 0.023 of the coin's usual move (5.34 %); normal drift in its direction -0.28 %, total -0.12 %; 7817 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.364 (below 1), 3749 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-02.c1_up-run-gain-fades-in-a-day_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-02.c1_up-run-gain-fades-in-a-day_4h`
Measure: `measure.py`
