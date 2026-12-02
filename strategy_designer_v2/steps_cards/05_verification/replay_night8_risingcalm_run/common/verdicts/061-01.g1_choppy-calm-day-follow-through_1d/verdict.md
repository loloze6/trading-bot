---
plan: 061-01.g1_choppy-calm-day-follow-through_1d
idea: 061-01.g1_choppy-calm-day-follow-through
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4225 of 4225; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar forward return minus coin mean 5-bar return on forecast (grid bars, forecast != 0, coins pooled): 0.00015192; OLS slope t: 0.536904 (threshold: confirm: slope > 0 with t >= 2 (and check > 0); reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean of sign(forecast) x (5-bar fwd return - coin mean 5-bar return) on grid bars with |forecast| >= 10: 0.00506875, passed: True
- Counts: grid cases with a non-zero forecast: 820, grid cases with |forecast| >= 10: 370
- Decided by: The slope's |t| is below 2. No effect (common/verdicts.md): t in the idea's direction +0.537 (below 1), 370 cases (30 needed).
- Reading: The coin's mean 5-bar return is taken over all its non-overlapping grid bars (positions 0,5,10,... of each window) of all windows. The regression is OLS with an intercept. A minimum count not reached gives 'not observable', as the workflow requires, in place of the plan's 'inconclusive'.
- Size: unusual move +0.18 % (t 0.38, the cases of one day together: 518 days) per case over 5 bars, 0.019 of the coin's usual move (11.28 %); normal drift in its direction +0.01 %, total +0.19 %; 946 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.537 (below 1), 370 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.g1_choppy-calm-day-follow-through_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.g1_choppy-calm-day-follow-through_1d`
Measure: `measure.py`
