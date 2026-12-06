---
plan: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues_1d
idea: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1649 of 1649; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return on forecast (post_pipeline_value), day-clustered: 0.00194634; t (day-clustered): 1.87378 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; min 100 cases on 60 distinct days)
- Supporting check: none
- Counts: cases: 333, distinct days: 187
- Decided by: Inconclusive rule met: the slope's t lies between -2 and 2.
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0, regime_trend 'rising' and regime_agitation 'calm' and a full 5-bar forward return in the window; the coin's drift is the mean 5-bar grid return over all its windows; 'cases on the same day combined' is read as an OLS slope with a day-clustered (CR1) standard error; the plan's 'fewer than 100 cases / 60 days' is reported as not observable per the workflow's minimum-count rule.
- Size: unusual move +0.66 % (t 1.04, the cases of one day together: 291 days) per case over 5 bars, 0.045 of the coin's usual move (10.58 %); normal drift in its direction +0.85 %, total +1.51 %; 404 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.874 (not below 1), 333 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues_1d`
Measure: `measure.py`
