---
plan: 038-02_agitated-fall-vs-swing-rebound_1d
idea: 038-02_agitated-fall-vs-swing-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, bars with forecast > 0: 0.000327849; OLS slope t: 1.3354 (threshold: slope t >= 2 (with mean excess > 0 and >= 100 cases) confirms; slope t <= -2 or mean excess t <= -2 (>= 100 cases) rejects)
- Supporting check: mean next-day excess return above 0 (t 3.370): 0.00494878, passed: True
- Counts: cases with forecast > 0: 778
- Decided by: A slope t between -2 and 2 (or not computable) with at least 100 cases.
- Reading: Situation bars are those whose raw scaled_fall value is below 0 (a fall), expected side long; cases are all bars of all coins pooled with forecast > 0 and a next bar in the same window, regressed by OLS with intercept, and the coin's mean daily return is the mean of all its 1-bar returns over all windows.
- Size: unusual move +0.45 % (t 1.82, the cases of one day together: 327 days) per case over 1 bars, 0.106 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.58 %; 508 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.335 (not below 1), 778 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_steadydecline_run/plans/038-02_agitated-fall-vs-swing-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_steadydecline_run/backtests/038-02_agitated-fall-vs-swing-rebound_1d`
Measure: `measure.py`
