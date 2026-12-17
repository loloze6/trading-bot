---
plan: 133-03.g1.g4.g2_choppy-night-move-day-reversal_1h
idea: 133-03.g1.g4.g2_choppy-night-move-day-reversal
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (22750 of 22750; 90 % needed).
Evidence:
- Main measure: slope of 24-bar excess return on the case forecast: 0.000287057; day-clustered OLS slope t: 2.48609 (threshold: confirm: slope > 0 with t >= 2 (and supporting check); reject: slope < 0 with t <= -2)
- Supporting check: top-third minus bottom-third forecast-signed excess return (|forecast|): 0.00367484, passed: True
- Counts: coin-day cases: 7546, distinct days: 2520
- Decided by: The slope is positive with t >= 2 and the top third by |forecast| beats the bottom third.
- Reading: A case is a coin-day whose 03:00 UTC close bar has regime_trend 'choppy' and a full 24-bar return inside its window, its forecast the mean of that day's recorded 01:00-03:00 close forecasts (zeros included), the slope is OLS with a day-clustered (CR0 x G/(G-1)) t, and thirds are the bottom and top floor(n/3) cases by |forecast|.
- Size: unusual move +0.20 % (t 2.25, the cases of one day together: 2478 days) per case over 24 bars, 0.038 of the coin's usual move (5.31 %); normal drift in its direction -0.00 %, total +0.19 %; 7452 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0001954 on the check half (2022 onward) against +0.0002871 on every window
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.g1.g4.g2_choppy-night-move-day-reversal_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g4.g2_choppy-night-move-day-reversal_1h`
Measure: `measure.py`
