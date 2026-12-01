---
plan: 041-03_agitated-fall-drop-vs-range-rebound_1d
idea: 041-03_agitated-fall-drop-vs-range-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (return minus coin's all-window mean daily return): 0.00249223; t of the weighted mean, cases of a day summed: 1.04958 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast: 0.00010108, passed: True
- Counts: cases: 2080, distinct days: 727
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are bars with forecast > 0 whose regime_trend is 'falling' and regime_agitation is 'agitated', the next-day return stays inside the window (a window's last bar has none), the t clusters cases by UTC day (weighted deviations summed per day, with a G/(G-1) correction), the slope is an OLS of excess return on forecast, and the plan's minimum of 100 cases on 60 distinct days, when not reached, gives 'not observable' as the workflow requires.
- Size: unusual move +0.22 % (t 0.86, the cases of one day together: 555 days) per case over 1 bars, 0.046 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.30 %; 1412 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.050 (not below 1), 2080 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_steadydecline_run/plans/041-03_agitated-fall-drop-vs-range-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/common/backtests/041-03_agitated-fall-drop-vs-range-rebound_1d`
Measure: `measure.py`
