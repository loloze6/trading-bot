---
plan: 133-02.g2.d2_crowd-up-burst-in-uptrend_1d
idea: 133-02.g2.d2_crowd-up-burst-in-uptrend
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2399 of 2399; 90 % needed).
Evidence:
- Main measure: mean 10-bar excess return of long bets over the coin's holding drift: 0.0416964; t of the mean, same-day cases summed: 3.20394 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: least-squares slope of 10-bar excess return on case forecast > 0: 0.00433065, passed: True
- Counts: cases: 773, distinct days: 518
- Decided by: Confirm rule met: mean excess return above 0 with t >= 2 and a positive slope on the forecast.
- Reading: Active bars are those with forecast != 0 whose 3-day close-to-close return is computable inside the window (the first 3 bars of each window are left out), a bar with a missing raw component counts as not agreeing; a case is the first bet (forecast rise >= 2 points from its lowest long level since the last bet, reset to 0 when flat or short) in each 10-bar grid cell from each window's first row, its excess return uses the coin's mean 10-bar return on that grid over all its windows, the t sums deviations per UTC day with a D/(D-1) correction, and the plan's 'fewer than 30 cases or days' is reported as 'not observable'.
- Size: unusual move +4.17 % (t 3.21, the cases of one day together: 518 days) per case over 10 bars, 0.207 of the coin's usual move (16.50 %); normal drift in its direction +1.54 %, total +5.71 %; 773 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.d2_crowd-up-burst-in-uptrend_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/common/backtests/133-02.g2.d2_crowd-up-burst-in-uptrend_1d`
Measure: `measure.py`
