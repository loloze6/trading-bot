---
plan: 133-02.g2.d2_crowd-up-burst-in-uptrend_1d
idea: 133-02.g2.d2_crowd-up-burst-in-uptrend
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (898 of 898; 90 % needed).
Evidence:
- Main measure: mean 10-bar excess return of long bets over the coin's holding drift: 0.0639885; t of the mean, same-day cases summed: 2.48904 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of 10-bar excess return on case forecast > 0: 0.00433398, passed: True
- Counts: cases: 291, distinct days: 232
- Decided by: Confirm rule met: mean excess return above 0 with t >= 2 and a positive slope on the forecast.
- Reading: Active bars are those with forecast != 0 whose 3-day close-to-close return is computable inside the window (the first 3 bars of each window are left out), a bar with a missing raw component counts as not agreeing; a case is the first bet (forecast rise >= 2 points from its lowest long level since the last bet, reset to 0 when flat or short) in each 10-bar grid cell from each window's first row, its excess return uses the coin's mean 10-bar return on that grid over all its windows, the t sums deviations per UTC day with a D/(D-1) correction, and the plan's 'fewer than 30 cases or days' is reported as 'not observable'.
- Size: unusual move +6.40 % (t 2.49, the cases of one day together: 232 days) per case over 10 bars, 0.281 of the coin's usual move (17.08 %); normal drift in its direction +1.38 %, total +7.78 %; 291 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.02575 on the check half (2022 onward) against +0.06399 on every window
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.d2_crowd-up-burst-in-uptrend_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.d2_crowd-up-burst-in-uptrend_1d`
Measure: `measure.py`
