---
plan: 059-01.b1.b1_choppy-calm-rise-two-weeks_1d
idea: 059-01.b1.b1_choppy-calm-rise-two-weeks
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2253 of 2253; 90 % needed).
Evidence:
- Main measure: OLS slope of the 14-bar excess forward return on the forecast (grid cells, forecast > 0, coins pooled): 0.00488071; slope t, day-clustered: 1.32729 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean-excess t <= -2)
- Supporting check: mean excess 14-bar return over the cells > 0: 0.00659994, passed: True
- Counts: grid cells with forecast > 0: 157, days the cells fall on: 69
- Decided by: Inconclusive rule: the slope's t (1.327286206684738) is between -2 and 2 and the mean excess return's t (0.22989454045297783) is above -2.
- Reading: Situation = the raw scaled 7-day return (weekly_rise last_history_value, from prices where unrecorded) > 0 on long bars, the regime left to code; the coin's mean 14-bar return is the mean over all its grid cells in all windows; t's use day-clustered (CR, G/(G-1)) standard errors with an intercept in the slope's regression; the plan's 100-cell minimum, when unmet, gives 'not observable'.
- Size: unusual move +1.83 % (t 1.24, the cases of one day together: 219 days) per case over 14 bars, 0.082 of the coin's usual move (17.89 %); normal drift in its direction +1.61 %, total +3.44 %; 313 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.327 (not below 1), 69 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1_choppy-calm-rise-two-weeks_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1_choppy-calm-rise-two-weeks_1d`
Measure: `measure.py`
