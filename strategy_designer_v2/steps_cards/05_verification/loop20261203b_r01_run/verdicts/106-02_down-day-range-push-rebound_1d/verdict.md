---
plan: 106-02_down-day-range-push-rebound_1d
idea: 106-02_down-day-range-push-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1073 of 1073; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 3-bar return over holding: 0.00326444; t of weighted mean, same-day cases pooled: 0.462737 (threshold: confirm: positive with t >= 2 (and upper-minus-lower > 0); reject: negative with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return (median forecast split): -0.00919697, passed: False
- Counts: cases: 321, distinct days: 217
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.463 (below 1), 321 cases (30 needed).
- Reading: Down day = recorded raw fall_in_range > 0 with close below the previous close in the same window (first row: raw value alone); cases = forecast > 0 with regime_trend 'choppy' and regime_agitation 'agitated' on grid rows 0,3,6,... with a full 3-bar forward return in the window; holding = the coin's mean 3-bar return on the same grid over all its windows; t = forecast-weighted mean over its day-clustered standard error (weighted deviations summed per UTC day, G/(G-1) correction); median split: upper = forecast strictly above the median, lower = at or below; fewer than 30 cases or 30 distinct days is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.27 % (t 0.60, the cases of one day together: 412 days) per case over 3 bars, 0.038 of the coin's usual move (8.52 %); normal drift in its direction +0.54 %, total +0.81 %; 583 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.463 (below 1), 321 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/106-02_down-day-range-push-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/106-02_down-day-range-push-rebound_1d`
Measure: `measure.py`
