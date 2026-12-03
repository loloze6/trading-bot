---
plan: 058-02.b2.b1_calm-range-continuation-more-coins_1d
idea: 058-02.b2.b1_calm-range-continuation-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4207 of 4207; 90 % needed).
Evidence:
- Main measure: OLS slope of the excess 5-bar forward return on the forecast (non-overlapping grid, nonzero forecast): 8.01728e-05; slope t, day-clustered: 0.204205 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 grid cases over at least 50 distinct days)
- Supporting check: none
- Counts: grid cases with a nonzero forecast: 825, distinct days: 267
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.204 (below 1), 825 cases (30 needed).
- Reading: The situation holds on every bar and the expected side is the sign of the raw range position (last_history_value, recomputed from 20-bar highs/lows within the window where missing; a raw value of 0 counts as no side); the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows and bars; the slope is a one-variable OLS slope with intercept and its t uses day-clustered errors (score deviations summed per UTC day, G/(G-1) correction); the plan's minimum counts give 'not observable'.
- Size: unusual move +0.19 % (t 0.44, the cases of one day together: 508 days) per case over 5 bars, 0.015 of the coin's usual move (11.38 %); normal drift in its direction +0.09 %, total +0.28 %; 842 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.204 (below 1), 825 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b2.b1_calm-range-continuation-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b2.b1_calm-range-continuation-more-coins_1d`
Measure: `measure.py`
