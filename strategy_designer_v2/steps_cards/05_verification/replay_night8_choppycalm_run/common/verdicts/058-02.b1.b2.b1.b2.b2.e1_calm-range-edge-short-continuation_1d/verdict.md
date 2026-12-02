---
plan: 058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d
idea: 058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (17373 of 17373; 90 % needed).
Evidence:
- Main measure: t of the slope of 2-bar drift-adjusted forward return on range_pos post_pipeline_value: 1.49762; day-clustered OLS slope t: 1.49762 (threshold: t >= 2 (with timing gain > 0) confirms; t <= -2 rejects; between is inconclusive)
- Supporting check: book mean daily return minus market-rise gain (timing gain), before costs: 0.00162476, passed: True
- Counts: grid cases: 8588, distinct days: 1297
- Decided by: The slope's t is between -2 and 2.
- Reading: Regression with an intercept, day-clustered sandwich errors with the G/(G-1)(N-1)/(N-K) correction, the normal drift being the coin's mean 2-bar return on all grid bars of all its windows; the timing gain uses position x next close-to-close return (before costs) on calm coin-days (the book on the days of its regime), averaged over coins per day then over days, minus position x the coin's all-window mean daily return averaged the same way; the situation side is the sign of the close's 20-bar high-low range position minus one half, from prices, or from last_history_value against its mid-range level where 20 bars are not in the window.
- Size: unusual move +0.24 % (t 1.52, the cases of one day together: 1646 days) per case over 2 bars, 0.037 of the coin's usual move (6.77 %); normal drift in its direction +0.01 %, total +0.25 %; 5217 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.498 (not below 1), 8588 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b2.e1_calm-range-edge-short-continuation_1d`
Measure: `measure.py`
