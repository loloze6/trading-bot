---
plan: 051-01_falling-agitated-scaled-fall-next-day-rebound_1d
idea: 051-01_falling-agitated-scaled-fall-next-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: mean next-day unusual move over bars with forecast > 0 (return minus coin's all-window mean daily return): 0.0020997; t of the mean, cases of one day pooled: 1.03845 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0 with t >= 2; reject: mean < 0 with t <= -2 or slope < 0 with t <= -2)
- Supporting check: slope of next-day unusual move on forecast (t, day-pooled: 0.6858): 0.000189563, passed: False
- Counts: cases: 2080, distinct case days: 727
- Decided by: Neither the confirm nor the reject rule is met (the inconclusive rule: any other result).
- Reading: Situation = bars where the raw scaled return is below 0 (a down day) with a positive forecast (long), the regime being checked separately; cases are all bars with forecast > 0 having a next close in the same window (horizon 1 bar, so every bar is on the grid); the coin's mean daily return is over every 1-bar return of all its windows; day-pooled t uses deviations summed per UTC day (cluster-robust, G/(G-1) correction); the plan's 'fewer than 30 distinct case days' is applied as the minimum count (not observable).
- Size: unusual move +0.15 % (t 0.59, the cases of one day together: 535 days) per case over 1 bars, 0.032 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.22 %; 1369 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.038 (not below 1), 727 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/051-01_falling-agitated-scaled-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/common/backtests/051-01_falling-agitated-scaled-fall-next-day-rebound_1d`
Measure: `measure.py`
