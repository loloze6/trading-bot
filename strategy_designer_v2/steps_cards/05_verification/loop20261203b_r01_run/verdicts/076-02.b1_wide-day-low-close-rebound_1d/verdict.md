---
plan: 076-02.b1_wide-day-low-close-rebound_1d
idea: 076-02.b1_wide-day-low-close-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (411 of 411; 90 % needed).
Evidence:
- Main measure: mean next-day excess return over holding, forecast > 0: 0.0115861; t of the mean, cases of one day together: 2.81212 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast > 0: 0.00133718, passed: True
- Counts: cases: 406, distinct days: 301
- Decided by: The mean excess return is positive with a t of 2 or more and the slope on the forecast is above 0.
- Reading: the situation is rebuilt from prices as close location (close-low)/(high-low) < 0.5 and (range/close) over its 20-bar in-window mean including the current bar minus 1 > 0, active bars in a window's first 19 rows (no 20-bar history in the record) are left out of the agreement share; the one-bar grid takes every bar, holding is each coin's mean one-bar return over all its windows, and the day-clustered t sums the cases' deviations per UTC day with a G/(G-1) correction (the ordinary t when each day has one case).
- Size: unusual move +1.25 % (t 2.71, the cases of one day together: 257 days) per case over 1 bars, 0.262 of the coin's usual move (4.73 %); normal drift in its direction +0.17 %, total +1.42 %; 344 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.003 on the check half (2022 onward) against +0.01159 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/076-02.b1_wide-day-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/076-02.b1_wide-day-low-close-rebound_1d`
Measure: `measure.py`
