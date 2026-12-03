---
plan: 103-02.b1_scaled-sharp-fall-rebound_1d
idea: 103-02.b1_scaled-sharp-fall-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1073 of 1073; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast: 0.000918652; slope t, day-clustered (cases on the same day summed): 2.03568 (threshold: positive slope with t >= 2 to confirm (with mean excess > 0); negative slope with t <= -2 to reject)
- Supporting check: mean next-day return in excess of holding the coin: 0.00332565, passed: True
- Counts: cases: 1064, days: 703, active bars: 1073
- Decided by: Confirm: the slope is positive with t >= 2 and the mean excess next-day return is above 0, with at least 80 cases.
- Reading: Cases are bars with regime_trend 'choppy' and regime_agitation 'agitated' and forecast > 0 that have a next close in the same window, each coin's mean daily return is over all its next-day returns in all windows, and 'cases on the same day summed' is read as an OLS slope with standard errors clustered by UTC day (score contributions summed per day, CR1 correction).
- Size: unusual move +0.52 % (t 1.71, the cases of one day together: 456 days) per case over 1 bars, 0.116 of the coin's usual move (4.73 %); normal drift in its direction +0.17 %, total +0.69 %; 683 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0005706 on the check half (2022 onward) against +0.0009187 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/103-02.b1_scaled-sharp-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-02.b1_scaled-sharp-fall-rebound_1d`
Measure: `measure.py`
