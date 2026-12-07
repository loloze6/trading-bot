---
plan: 107-02.e2.e2_quietest-calm-uptrend-rises_1d
idea: 107-02.e2.e2_quietest-calm-uptrend-rises
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2719 of 2719; 90 % needed).
Evidence:
- Main measure: slope of 20-bar forward return minus drift on forecast: 0.00342497; OLS slope t: 0.217124 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 30 cases)
- Supporting check: none
- Counts: cases: 129
- Decided by: The t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.217 (below 1), 129 cases (30 needed).
- Reading: Cases are the grid bars (positions 0, 20, 40, ... of each window) with regime_trend 'rising', regime_agitation 'calm', a nonzero forecast and a close 20 bars later in the same window; the drift is the coin's mean non-overlapping 20-bar grid return over all its windows; the slope and its t come from an ordinary least-squares fit with an intercept; the plan's 30-case minimum is treated as a minimum count.
- Size: unusual move -1.99 % (t -0.72, the cases of one day together: 82 days) per case over 20 bars, -0.071 of the coin's usual move (24.68 %); normal drift in its direction +3.42 %, total +1.43 %; 109 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.217 (below 1), 129 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-02.e2.e2_quietest-calm-uptrend-rises_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-02.e2.e2_quietest-calm-uptrend-rises_1d`
Measure: `measure.py`
