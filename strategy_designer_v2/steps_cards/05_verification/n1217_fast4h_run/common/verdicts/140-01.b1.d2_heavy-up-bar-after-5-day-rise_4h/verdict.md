---
plan: 140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h
idea: 140-01.b1.d2_heavy-up-bar-after-5-day-rise
fit: adapted
status: confirmed
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 6-bar return after each case minus the coin's normal 6-bar drift: 0.00230505; t of the mean, cases pooled by day: 2.16562 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 6-bar return on forecast at the case: 0.000375331, passed: True
- Counts: cases: 12520, days: 2766
- Decided by: Mean excess 6-bar return above 0 with t >= 2 and a positive slope on the forecast (confirm rule).
- Reading: Situation = close above prior close and volume >= 1.5x the mean of the 30 prior bars of the same window, long side; active bars whose 30-bar volume history or prior close is not in the window are left out of the agreement; a case is the first long bet (forecast rise >= 2 points from its low since the last bet, from 0 after flat) in each 6-bar grid cell from each window's first row, measured from that bar's close over 6 bars inside the window, with the coin's drift as the mean of its non-overlapping 6-bar returns over all windows and the t pooling deviations by UTC day of the signal bar; fewer than 100 cases is reported as not observable.
- Size: unusual move +0.23 % (t 2.17, the cases of one day together: 2766 days) per case over 6 bars, 0.035 of the coin's usual move (5.50 %); normal drift in its direction +0.18 %, total +0.41 %; 12520 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/common/backtests/140-01.b1.d2_heavy-up-bar-after-5-day-rise_4h`
Measure: `measure.py`
