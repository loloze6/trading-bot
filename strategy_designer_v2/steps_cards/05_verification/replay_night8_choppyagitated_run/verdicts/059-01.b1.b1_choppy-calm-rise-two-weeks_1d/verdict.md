---
plan: 059-01.b1.b1_choppy-calm-rise-two-weeks_1d
idea: 059-01.b1.b1_choppy-calm-rise-two-weeks
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2183 of 2183; 90 % needed).
Evidence:
- Main measure: OLS slope of the 14-bar excess forward return on the forecast (grid cells, forecast > 0, coins pooled): 0.00362233; slope t, day-clustered: 1.2491 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean-excess t <= -2)
- Supporting check: mean excess 14-bar return over the cells > 0: 0.00885546, passed: True
- Counts: grid cells with forecast > 0: 147, days the cells fall on: 60
- Decided by: Inconclusive rule: the slope's t (1.2490953371981037) is between -2 and 2 and the mean excess return's t (0.35153246424937046) is above -2.
- Reading: Situation = the raw scaled 7-day return (weekly_rise last_history_value, from prices where unrecorded) > 0 on long bars, the regime left to code; the coin's mean 14-bar return is the mean over all its grid cells in all windows; t's use day-clustered (CR, G/(G-1)) standard errors with an intercept in the slope's regression; the plan's 100-cell minimum, when unmet, gives 'not observable'.
- Size: unusual move +1.14 % (t 0.83, the cases of one day together: 206 days) per case over 14 bars, 0.049 of the coin's usual move (18.92 %); normal drift in its direction +2.22 %, total +3.36 %; 315 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.249 (not below 1), 60 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1_choppy-calm-rise-two-weeks_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/backtests/059-01.b1.b1_choppy-calm-rise-two-weeks_1d`
Measure: `measure.py`
