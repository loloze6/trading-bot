---
plan: 107-02_deep-thin-fall-rebound_1d
idea: 107-02_deep-thin-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1116 of 1116; 90 % needed).
Evidence:
- Main measure: slope of excess 5-bar forward return on forecast: 0.000715742; regression slope t: 0.701771 (threshold: confirm if t >= 2 (with mean excess > 0); reject if t <= -2)
- Supporting check: mean excess 5-bar return over cases with forecast > 0 is above 0: -0.003368, passed: False
- Counts: cases: 221
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.702 (below 1), 221 cases (30 needed).
- Reading: Cases are grid bars at positions 0, 5, 10, ... of each window with a forward close 5 bars later in the same window, choppy calm and forecast > 0. The coin's mean 5-bar return is taken on the same grid over all bars of all its windows. The slope is the OLS slope of excess return on forecast, and its t is slope/stderr. The supporting check uses the same cases. The situation check takes a negative raw thin_fall value as the 3-day fall, or the 3-day close return where the raw value is missing.
- Size: unusual move +0.16 % (t 0.25, the cases of one day together: 268 days) per case over 5 bars, 0.016 of the coin's usual move (11.55 %); normal drift in its direction +0.48 %, total +0.64 %; 353 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.702 (below 1), 221 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/107-02_deep-thin-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/107-02_deep-thin-fall-rebound_1d`
Measure: `measure.py`
