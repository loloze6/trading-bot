---
plan: 093-01_rising-wide-bar-continuation_4h
idea: 093-01_rising-wide-bar-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of next 6-bar return minus normal drift on forecast (grid bars with forecast > 0): 0.000879039; OLS slope t: 3.86034 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: top fifth by forecast: mean 6-bar return minus normal drift > 0: 0.0102245, passed: True
- Counts: grid cases: 9705, top fifth cases: 1941
- Decided by: The slope is positive with t >= 2 and the top fifth's mean excess return is above 0.
- Reading: The rising profile is read from the recorded regime ('unknown', run when profile_trend > 10); the normal drift is each coin's mean 6-bar return over all grid bars of all its windows; the slope and its t are one pooled OLS over all coins' cases; the top fifth is the cases with a forecast at or above the cases' 80th percentile.
- Size: unusual move +0.23 % (t 1.66, the cases of one day together: 2757 days) per case over 6 bars, 0.033 of the coin's usual move (5.34 %); normal drift in its direction +0.27 %, total +0.50 %; 9945 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.000192 on the check half (2022 onward) against +0.000879 on every window
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/093-01_rising-wide-bar-continuation_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/093-01_rising-wide-bar-continuation_4h`
Measure: `measure.py`
