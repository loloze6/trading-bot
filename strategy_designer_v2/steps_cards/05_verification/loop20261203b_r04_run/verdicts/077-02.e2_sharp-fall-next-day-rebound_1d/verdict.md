---
plan: 077-02.e2_sharp-fall-next-day-rebound_1d
idea: 077-02.e2_sharp-fall-next-day-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: day-clustered t of slope of next-bar excess return on forecast: 0.000206883; day-clustered slope t: 0.719868 (threshold: slope t >= 2 confirms (with mean excess > 0), t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean next-bar excess return of cases > 0: 0.000792874, passed: True
- Counts: cases: 1187, distinct days: 576
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.720 (below 1), 1187 cases (30 needed).
- Reading: Situation = bars whose raw scaled_fall value (or, where not recorded, the 1-bar close return) is below 0, side long; cases need a next bar in the same window and a recorded post_pipeline_value; the slope's t uses an OLS with intercept and day-clustered (cases of the same UTC day together) sandwich standard errors with the usual G/(G-1)*(N-1)/(N-K) correction; the plan's minimum counts (100 cases, 60 days) are applied as 'not observable'.
- Size: unusual move +0.03 % (t 0.10, the cases of one day together: 411 days) per case over 1 bars, 0.003 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 774 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.720 (below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/077-02.e2_sharp-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/077-02.e2_sharp-fall-next-day-rebound_1d`
Measure: `measure.py`
