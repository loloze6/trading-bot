---
plan: 094-01_light-volume-day-week-fall_1d
idea: 094-01_light-volume-day-week-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of 7-bar excess return over holding on the forecast, grid cases with forecast < 0: 0.0016842; day-clustered OLS slope t: 2.19071 (threshold: confirm: slope > 0 with t >= 2 (day-clustered); reject: slope < 0 with t <= -2, or mean excess > 0 with t >= 2)
- Supporting check: mean 7-bar excess return of the cases, t <= -2 (day-clustered): -0.00634966, passed: False
- Counts: grid cases: 2487, distinct days: 435
- Decided by: Inconclusive: the slope is significant (t = 2.19) but the mean excess return is not a significant fall (t = -0.96).
- Reading: Grid cells are the bars at positions 0, 7, 14, ... of each window with a full 7-bar forward return inside it; the holding mean is each coin's mean over all such cells in all windows; the slope's t uses a day-clustered sandwich error (CR1), the mean's t the deviations summed per day; the plan's minimum of 100 cases on 60 days gives 'not observable' when not reached, as the workflow requires.
- Size: unusual move +0.38 % (t 1.02, the cases of one day together: 1411 days) per case over 7 bars, 0.013 of the coin's usual move (14.90 %); normal drift in its direction -0.89 %, total -0.51 %; 3551 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.191 (not below 1), 2487 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/094-01_light-volume-day-week-fall_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/094-01_light-volume-day-week-fall_1d`
Measure: `measure.py`
