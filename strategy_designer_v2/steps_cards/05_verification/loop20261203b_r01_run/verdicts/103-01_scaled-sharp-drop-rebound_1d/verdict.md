---
plan: 103-01_scaled-sharp-drop-rebound_1d
idea: 103-01_scaled-sharp-drop-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1073 of 1073; 90 % needed).
Evidence:
- Main measure: t of the pooled OLS slope of next-day excess return on forecast (forecast > 0): 3.25654; OLS slope t: 3.25654 (threshold: confirm: t >= 2 with top-fifth minus rest > 0; reject: t <= -2; else inconclusive)
- Supporting check: mean next-day excess return, top fifth by forecast minus other four fifths: 0.01323, passed: True
- Counts: bars with forecast above 0: 1064, distinct days: 703
- Decided by: The slope's t is 2 or more and the top-fifth minus rest difference is above 0.
- Reading: The situation is a raw scaled one-day return below 0 with a positive forecast (recomputed from closes where the component is not recorded); the regression uses every bar with forecast above 0 and a next close in the same window, excess over the coin's mean daily close-to-close return over all its windows; the top fifth is the bars with forecast at or above the pooled 80th percentile of forecast; distinct days are UTC calendar dates; a minimum not reached gives 'not observable'.
- Size: unusual move +0.50 % (t 1.50, the cases of one day together: 409 days) per case over 1 bars, 0.113 of the coin's usual move (4.73 %); normal drift in its direction +0.17 %, total +0.67 %; 583 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +1.648 on the check half (2022 onward) against +3.257 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/103-01_scaled-sharp-drop-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-01_scaled-sharp-drop-rebound_1d`
Measure: `measure.py`
