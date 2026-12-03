---
plan: 051-02_falling-agitated-range-scaled-next-day-rebound_1d
idea: 051-02_falling-agitated-range-scaled-next-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (over coin's mean daily return): 0.00162288; t of weighted mean, cases of one day summed: 0.702218 (threshold: confirm: > 0 with t >= 2 and supporting check passed; reject: < 0 with t <= -2)
- Supporting check: top-half minus bottom-half mean excess return, Welch t >= 1: 1.04983, passed: True
- Counts: distinct days with cases: 576, cases: 1187, top half cases: 593, bottom half cases: 594
- Decided by: Main t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.702 (below 1), 576 cases (30 needed).
- Reading: Situation = raw scaled_fall > 0 (prices when unrecorded) with forecast > 0; the t clusters forecast-weighted deviations summed per UTC day (Sum_d(Sum w(r-m))^2/(Sum w)^2 with D/(D-1)); top half = cases with forecast above the cases' median, bottom half = the rest, unweighted means; the plan's 'fewer than 30 distinct days' minimum is reported as not observable.
- Size: unusual move +0.06 % (t 0.25, the cases of one day together: 427 days) per case over 1 bars, 0.011 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.16 %; 800 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.702 (below 1), 576 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/051-02_falling-agitated-range-scaled-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/051-02_falling-agitated-range-scaled-next-day-rebound_1d`
Measure: `measure.py`
