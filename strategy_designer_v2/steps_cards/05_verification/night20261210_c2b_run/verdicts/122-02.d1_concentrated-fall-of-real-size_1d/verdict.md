---
plan: 122-02.d1_concentrated-fall-of-real-size_1d
idea: 122-02.d1_concentrated-fall-of-real-size
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1359 of 1359; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar excess return on forecast, regime bars, day-combined: 0.00244892; OLS slope t, day-clustered: 2.71931 (threshold: confirm t >= 2 with supporting check; reject t <= -2; else inconclusive; needs >= 30 positive-forecast grid cases on >= 20 days)
- Supporting check: mean excess 5-bar return of positive-forecast grid cases above 0: 0.0174079, passed: True
- Counts: grid cases in regime: 538, grid cases with forecast above 0: 251, distinct days of cases with forecast above 0: 122, distinct days in sample: 200
- Decided by: The slope's t is 2 or more and the mean excess return of positive-forecast cases is above 0.
- Reading: Situation = raw component value > 0 (below the 60-day high with a fall over the last 3 bars; price-rebuilt where the raw value is missing) on the long side; regime bars = regime_trend 'falling' and regime_agitation 'agitated'; the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows; 'cases on the same day combined into one' is read as an OLS slope with standard errors clustered by calendar day (deviations summed per day); minimum counts not reached give 'not observable' per the workflow.
- Size: unusual move +0.48 % (t 0.71, the cases of one day together: 251 days) per case over 5 bars, 0.047 of the coin's usual move (11.59 %); normal drift in its direction +0.40 %, total +0.89 %; 409 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002761 on the check half (2022 onward) against +0.002449 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-02.d1_concentrated-fall-of-real-size_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-02.d1_concentrated-fall-of-real-size_1d`
Measure: `measure.py`
