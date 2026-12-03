---
plan: 043-01_falling-agitated-intraday-drop-rebound_1d
idea: 043-01_falling-agitated-intraday-drop-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (785 of 785; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (day-clustered t): 0.000449849; day-clustered t: 1.66237 (threshold: confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2)
- Supporting check: forecast-weighted mean excess return > 0: 0.00683025, passed: True
- Counts: cases: 775, distinct days: 467
- Decided by: Inconclusive rule: the slope t is between -2 and 2.
- Reading: Situation check: active bars (forecast != 0) must have a positive raw oc_drop (recomputed from open/close where not recorded) and a positive forecast; cases need close[t+1] in the same window, the coin's mean daily return is pooled over all its windows' bar-to-bar returns, the slope comes from OLS with an intercept, its clustered SE uses UTC calendar days with the G/(G-1)*(N-1)/(N-K) correction, and the plan's 'fewer than 100 cases or 50 days' rule is reported as 'not observable' per the workflow.
- Size: unusual move +0.48 % (t 1.73, the cases of one day together: 345 days) per case over 1 bars, 0.109 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.61 %; 539 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.662 (not below 1), 775 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/043-01_falling-agitated-intraday-drop-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/backtests/043-01_falling-agitated-intraday-drop-rebound_1d`
Measure: `measure.py`
