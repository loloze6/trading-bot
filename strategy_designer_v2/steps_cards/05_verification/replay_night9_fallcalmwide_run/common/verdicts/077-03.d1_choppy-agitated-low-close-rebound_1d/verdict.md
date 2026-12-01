---
plan: 077-03.d1_choppy-agitated-low-close-rebound_1d
idea: 077-03.d1_choppy-agitated-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1312 of 1312; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return over cases (forecast rise >= 2 on long side): 0.00595701; t of weighted mean, cases summed per day: 1.67754 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2; min 200 cases on 100 distinct days)
- Supporting check: OLS slope of next-day excess return on forecast, forecast > 0: 0.000759884, passed: True
- Counts: cases: 853, distinct days: 524
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean): inconclusive.
- Reading: Cases are forecast rises of >= 2 points from the lowest positive forecast since the last bet (reset to 0 when flat), every bar being a 1-bar grid cell; the coin mean is the mean of all its 1-bar returns across windows; the weighted mean's t uses weighted deviations summed per UTC day (cluster SE with D/(D-1)); the slope uses all bars with forecast > 0 and a next-day return.
- Size: unusual move +0.35 % (t 1.29, the cases of one day together: 524 days) per case over 1 bars, 0.073 of the coin's usual move (4.82 %); normal drift in its direction +0.14 %, total +0.49 %; 853 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.678 (not below 1), 853 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-03.d1_choppy-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-03.d1_choppy-agitated-low-close-rebound_1d`
Measure: `measure.py`
