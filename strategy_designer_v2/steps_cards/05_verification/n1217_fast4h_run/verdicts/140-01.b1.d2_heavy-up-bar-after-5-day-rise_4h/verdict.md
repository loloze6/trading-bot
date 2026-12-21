---
plan: 140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h
idea: 140-01.b1.d2_heavy-up-bar-after-5-day-rise
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 6-bar return after each case minus the coin's normal 6-bar drift: 0.00341741; t of the mean, cases pooled by day: 2.72912 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 6-bar return on forecast at the case: 0.000516392, passed: True
- Counts: cases: 7183, days: 2382
- Decided by: Mean excess 6-bar return above 0 with t >= 2 and a positive slope on the forecast (confirm rule).
- Reading: Situation = close above prior close and volume >= 1.5x the mean of the 30 prior bars of the same window, long side; active bars whose 30-bar volume history or prior close is not in the window are left out of the agreement; a case is the first long bet (forecast rise >= 2 points from its low since the last bet, from 0 after flat) in each 6-bar grid cell from each window's first row, measured from that bar's close over 6 bars inside the window, with the coin's drift as the mean of its non-overlapping 6-bar returns over all windows and the t pooling deviations by UTC day of the signal bar; fewer than 100 cases is reported as not observable.
- Size: unusual move +0.34 % (t 2.73, the cases of one day together: 2382 days) per case over 6 bars, 0.049 of the coin's usual move (5.50 %); normal drift in its direction +0.19 %, total +0.53 %; 7183 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001413 on the check half (2022 onward) against +0.003417 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h`
Measure: `measure.py`
