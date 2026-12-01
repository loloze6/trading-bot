---
plan: 041-03_agitated-fall-drop-vs-range-rebound_1d
idea: 041-03_agitated-fall-drop-vs-range-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (return minus coin's all-window mean daily return): 0.0058636; t of the weighted mean, cases of a day summed: 2.42174 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast: 0.000217538, passed: True
- Counts: cases: 778, distinct days: 471
- Decided by: The forecast-weighted mean excess next-day return is above 0 with t >= 2 and the supporting slope is positive.
- Reading: Cases are bars with forecast > 0 whose regime_trend is 'falling' and regime_agitation is 'agitated', the next-day return stays inside the window (a window's last bar has none), the t clusters cases by UTC day (weighted deviations summed per day, with a G/(G-1) correction), the slope is an OLS of excess return on forecast, and the plan's minimum of 100 cases on 60 distinct days, when not reached, gives 'not observable' as the workflow requires.
- Size: unusual move +0.52 % (t 1.86, the cases of one day together: 345 days) per case over 1 bars, 0.117 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.64 %; 541 cases
- Direction check on folds A, D (the years step 7 does not explore): agrees: main measure +0.002971 on the check folds against +0.005864 on every fold
Plan: `steps_cards/03_test_plan/replay_night7_steadydecline_run/plans/041-03_agitated-fall-drop-vs-range-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/backtests/041-03_agitated-fall-drop-vs-range-rebound_1d`
Measure: `measure.py`
