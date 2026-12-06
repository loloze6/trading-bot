---
plan: 040-02.d4_falling-agitated-fall-rebound_1d
idea: 040-02.d4_falling-agitated-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (post_pipeline_value), in-regime bars: 0.000165412; slope t, cases summed per day: 0.743307 (threshold: slope t >= 2 (with supporting check) confirms; slope t <= -2 rejects)
- Supporting check: mean next-day excess return on positive-forecast bars > 0 with t >= 1: 0.000792874, passed: False
- Counts: in-regime bars with a positive forecast: 1187, in-regime bars in the slope: 2407, days in the slope: 972
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.743 (below 1), 972 cases (30 needed).
- Reading: Situation checked as raw scaled_fall < 0 (day's return sign when unrecorded) with forecast > 0; in-regime = regime_trend 'falling' and regime_agitation 'agitated'; slope is OLS of excess return on post_pipeline_value over in-regime bars with that value recorded, its t clustered by UTC day (scores summed per day, G/(G-1) correction); positive-forecast bars use the forecast column; the supporting t is the ordinary t of the mean; the plan's minimum of 100 is reported as not observable.
- Size: unusual move +0.02 % (t 0.09, the cases of one day together: 419 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 781 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.743 (below 1), 972 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/040-02.d4_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/040-02.d4_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
