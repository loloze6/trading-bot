---
plan: 058-02.b2.b1_calm-range-continuation-more-coins_1d
idea: 058-02.b2.b1_calm-range-continuation-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4231 of 4231; 90 % needed).
Evidence:
- Main measure: OLS slope of the excess 5-bar forward return on the forecast (non-overlapping grid, nonzero forecast): 0.000166641; slope t, day-clustered: 0.411092 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 100 grid cases over at least 50 distinct days)
- Supporting check: none
- Counts: grid cases with a nonzero forecast: 820, distinct days: 311
- Decided by: Inconclusive rule: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.411 (below 1), 820 cases (30 needed).
- Reading: The situation holds on every bar and the expected side is the sign of the raw range position (last_history_value, recomputed from 20-bar highs/lows within the window where missing; a raw value of 0 counts as no side); the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows and bars; the slope is a one-variable OLS slope with intercept and its t uses day-clustered errors (score deviations summed per UTC day, G/(G-1) correction); the plan's minimum counts give 'not observable'.
- Size: unusual move +0.18 % (t 0.34, the cases of one day together: 531 days) per case over 5 bars, 0.014 of the coin's usual move (11.28 %); normal drift in its direction +0.08 %, total +0.26 %; 844 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.411 (below 1), 820 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b2.b1_calm-range-continuation-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b2.b1_calm-range-continuation-more-coins_1d`
Measure: `measure.py`
