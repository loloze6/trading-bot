---
plan: 094-01_rising-narrow-bar-fade_4h
idea: 094-01_rising-narrow-bar-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of 6-bar excess return on forecast (in-profile grid bars): 0.000704468; day-clustered t: 3.10181 (threshold: confirm if t >= 2 (with supporting check); reject if t <= -2)
- Supporting check: mean excess 6-bar return on forecast < 0 grid bars below 0: -0.00120327, passed: True
- Counts: grid bars with forecast < 0: 5637, coins with grid bars with forecast < 0: 9, in-profile grid bars: 9718, days clustered: 2722
- Decided by: Confirm: the slope's t is 2 or more and the mean excess return on forecast < 0 grid bars is below 0.
- Reading: Rising profile read as regime 'unknown' with `narrow` recorded and narrowness as raw compression > 0; drift is the coin's mean 6-bar return on the 0,6,12,... grid of all its windows; the minimum is read as at least 100 forecast < 0 grid bars in total spread over at least 5 distinct coins; the reject's t is the ordinary t of the mean over those bars.
- Size: unusual move +0.03 % (t 0.34, the cases of one day together: 2611 days) per case over 6 bars, -0.007 of the coin's usual move (5.34 %); normal drift in its direction -0.27 %, total -0.24 %; 8819 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (9 cases, 1156 days)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/094-01_rising-narrow-bar-fade_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/094-01_rising-narrow-bar-fade_4h`
Measure: `measure.py`
