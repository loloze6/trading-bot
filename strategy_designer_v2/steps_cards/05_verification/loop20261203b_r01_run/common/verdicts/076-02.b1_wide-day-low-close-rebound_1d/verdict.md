---
plan: 076-02.b1_wide-day-low-close-rebound_1d
idea: 076-02.b1_wide-day-low-close-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (507 of 507; 90 % needed).
Evidence:
- Main measure: mean next-day excess return over holding, forecast > 0: 0.00990974; t of the mean, cases of one day together: 2.38417 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast > 0: 0.000843334, passed: True
- Counts: cases: 500, distinct days: 330
- Decided by: The mean excess return is positive with a t of 2 or more and the slope on the forecast is above 0.
- Reading: the situation is rebuilt from prices as close location (close-low)/(high-low) < 0.5 and (range/close) over its 20-bar in-window mean including the current bar minus 1 > 0, active bars in a window's first 19 rows (no 20-bar history in the record) are left out of the agreement share; the one-bar grid takes every bar, holding is each coin's mean one-bar return over all its windows, and the day-clustered t sums the cases' deviations per UTC day with a G/(G-1) correction (the ordinary t when each day has one case).
- Size: unusual move +1.05 % (t 2.25, the cases of one day together: 282 days) per case over 1 bars, 0.221 of the coin's usual move (4.82 %); normal drift in its direction +0.14 %, total +1.20 %; 423 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/076-02.b1_wide-day-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/common/backtests/076-02.b1_wide-day-low-close-rebound_1d`
Measure: `measure.py`
