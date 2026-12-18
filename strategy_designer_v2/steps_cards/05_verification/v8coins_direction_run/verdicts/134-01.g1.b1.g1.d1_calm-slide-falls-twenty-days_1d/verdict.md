---
plan: 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d
idea: 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: abs(forecast)-weighted mean short-side 20-bar unusual move over new short bets: 0.0645749; t of the weighted mean, clustered by day: 2.11051 (threshold: confirm: > 0 with t >= 2 and supporting slope > 0; reject: < 0 with t <= -2)
- Supporting check: OLS slope of short-side unusual move on abs(forecast): 0.000319942, passed: True
- Counts: cases: 73, distinct days: 43
- Decided by: Confirm: the weighted mean short-side unusual move is above 0 with t >= 2 and the supporting slope is positive.
- Reading: The sharp fall is recomputed from closes as bar t-2's simple return over the 20-bar std of daily returns (window ending at or just before that bar, either counted), bars whose value cannot be computed inside the window are left out of the check, and the slide is close[t] < close[t-2]; a case is a new short bet (a rise of abs(forecast) of at least 2 points from its lowest level since the last bet, from 0 after a flat) taken once per 20-bar grid cell of each window (the first one), the drift is the coin's mean 20-bar return on the grid of all its windows, the t sums weighted deviations per day, the slope is an unweighted OLS, and the plan's minimum counts (30 cases, 20 days) give 'not observable' as the workflow requires.
- Size: unusual move +6.34 % (t 2.02, the cases of one day together: 43 days) per case over 20 bars, 0.268 of the coin's usual move (23.80 %); normal drift in its direction -1.52 %, total +4.82 %; 73 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (59 cases, 33 days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days_1d`
Measure: `measure.py`
