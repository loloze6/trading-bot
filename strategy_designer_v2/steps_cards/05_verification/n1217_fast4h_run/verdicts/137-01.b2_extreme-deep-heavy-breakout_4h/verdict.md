---
plan: 137-01.b2_extreme-deep-heavy-breakout_4h
idea: 137-01.b2_extreme-deep-heavy-breakout
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return of cases (return minus coin's normal 3-bar drift): 0.00168302; t of the mean, cases of one day pooled: 2.2335 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: cases' mean excess 3-bar return minus ordinary breakouts' (raw > 0, forecast < 2, grid bars): 0.00345318, passed: True
- Counts: cases: 10882, distinct days: 2684, ordinary breakouts: 1433
- Decided by: Mean excess return is positive with t >= 2 and the cases beat ordinary breakouts.
- Reading: A case is the first bar in each 3-bar grid cell (from each window's first row) where the forecast rose >= 2 from its long-side low since the last bet (reset to 0 when flat), the normal drift is the coin's mean grid 3-bar return over all windows, the day-pooled t uses summed deviations per UTC day of the signal bar with a G/(G-1) correction, and the plan's minimum counts lead to 'not observable'.
- Size: unusual move +0.17 % (t 2.23, the cases of one day together: 2684 days) per case over 3 bars, 0.043 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.25 %; 10882 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0003672 on the check half (2022 onward) against +0.001683 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/137-01.b2_extreme-deep-heavy-breakout_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-01.b2_extreme-deep-heavy-breakout_4h`
Measure: `measure.py`
