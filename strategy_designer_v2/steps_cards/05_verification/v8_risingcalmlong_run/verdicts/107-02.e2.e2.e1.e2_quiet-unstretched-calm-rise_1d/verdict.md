---
plan: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d
idea: 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2595 of 2595; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of 20-bar excess forward return on forecast, rising calm grid bars: -0.00646514; OLS slope t: -0.737678 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2)
- Supporting check: mean excess 20-bar forward return on regime grid cases with forecast > 0: 0.0372216, passed: True
- Counts: grid cases in the regime: 135, grid cases in the regime with forecast above 0: 125
- Decided by: The slope's t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.738 (below 1), 125 cases (30 needed).
- Reading: Situation taken as either graded condition holding (calm raw value below 0 or small_rise raw value below 0) with a positive forecast, an active bar with a missing raw value counting as not agreeing; the holding mean is each coin's mean 20-bar return on the non-overlapping grid of all its windows (all regimes); the slope is OLS with an intercept and its usual t; the plan's minimum counts (100 regime cases, 30 with forecast above 0) give 'not observable' when not reached.
- Size: unusual move -1.28 % (t -0.62, the cases of one day together: 113 days) per case over 20 bars, -0.037 of the coin's usual move (25.43 %); normal drift in its direction +3.18 %, total +1.90 %; 142 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.738 (below 1), 125 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise_1d`
Measure: `measure.py`
