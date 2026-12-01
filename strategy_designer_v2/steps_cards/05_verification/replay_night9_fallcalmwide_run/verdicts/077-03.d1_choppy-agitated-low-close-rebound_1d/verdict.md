---
plan: 077-03.d1_choppy-agitated-low-close-rebound_1d
idea: 077-03.d1_choppy-agitated-low-close-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1191 of 1191; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return over cases (forecast rise >= 2 on long side): 0.00799757; t of weighted mean, cases summed per day: 2.61528 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2; min 200 cases on 100 distinct days)
- Supporting check: OLS slope of next-day excess return on forecast, forecast > 0: 0.000970217, passed: True
- Counts: cases: 785, distinct days: 491
- Decided by: The main mean is above 0 with t >= 2 and the supporting slope is positive.
- Reading: Cases are forecast rises of >= 2 points from the lowest positive forecast since the last bet (reset to 0 when flat), every bar being a 1-bar grid cell; the coin mean is the mean of all its 1-bar returns across windows; the weighted mean's t uses weighted deviations summed per UTC day (cluster SE with D/(D-1)); the slope uses all bars with forecast > 0 and a next-day return.
- Size: unusual move +0.38 % (t 1.54, the cases of one day together: 491 days) per case over 1 bars, 0.077 of the coin's usual move (5.13 %); normal drift in its direction +0.14 %, total +0.51 %; 785 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.003734 on the check folds against +0.007998 on every fold
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-03.d1_choppy-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/backtests/077-03.d1_choppy-agitated-low-close-rebound_1d`
Measure: `measure.py`
