---
plan: 060-02.d1.d2_volume-signal-outside-crash-falls_1d
idea: 060-02.d1.d2_volume-signal-outside-crash-falls
fit: exact
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-5-bar excess return on forecast: 0.000126786; OLS slope t: 0.612319 (threshold: confirm: slope positive with t >= 2 and supporting check passes; reject: slope negative with t <= -2)
- Supporting check: book mean daily return minus market-rise gain (timing), before costs: 0.000213225, passed: True
- Counts: grid cases where the forecast is not 0: 2129
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.612 (below 1), 2129 cases (30 needed).
- Reading: Situation = falling profile (60-bar return below -10 %, the config's veto) and 20-bar return in [-20 %, 0 %), recomputed from closes inside each window and checked on active bars where it is computable (the detector's regime is used only if none is), the expected side being the sign of the raw log volume ratio; the main measure is one pooled OLS of (5-bar return minus the coin's mean grid 5-bar return over all windows) on the forecast across all coins; the supporting check uses the before-cost book built from the held position times the next bar's return, each day averaged over coins.
- Size: unusual move +0.48 % (t 1.91, the cases of one day together: 1145 days) per case over 5 bars, 0.033 of the coin's usual move (12.26 %); normal drift in its direction -0.19 %, total +0.29 %; 2628 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.612 (below 1), 2129 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingcalm_run/plans/060-02.d1.d2_volume-signal-outside-crash-falls_1d.md`
Record: `steps_cards/04_backtest/night8_fallingcalm_run/common/backtests/060-02.d1.d2_volume-signal-outside-crash-falls_1d`
Measure: `measure.py`
