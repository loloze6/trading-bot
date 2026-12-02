---
plan: 058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation_1d
idea: 058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (4231 of 4231; 90 % needed).
Evidence:
- Main measure: slope of 5-bar forward return minus coin's mean 5-bar return on forecast (non-overlapping grid, active bars): 0.000166641; t of the OLS slope, standard errors clustered by day: 0.410841 (threshold: confirm: slope > 0 with t >= 2 on >= 100 cases and timing gain > 0; reject: slope < 0 with t <= -2 on >= 100 cases)
- Supporting check: book's timing gain (mean daily gross return minus gain from the market's own rise, choppy-calm days): 0.00091641, passed: True
- Counts: grid cases: 820, days of the cases: 311, active bars: 4231
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.411 (below 1), 311 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with a non-zero forecast and a 5-bar return inside the window, the coin's mean 5-day return is the mean over all its windows' grid returns, the slope comes from OLS with an intercept and day-clustered (CR1) standard errors, the timing gain is read on the coin-days of the choppy calm regime from the regime columns using the position after each bar's trade times the next close-to-close return (before costs), and the plan's 'fewer than 100 grid cases' minimum is reported as not observable.
- Size: unusual move +0.18 % (t 0.34, the cases of one day together: 531 days) per case over 5 bars, 0.014 of the coin's usual move (11.28 %); normal drift in its direction +0.08 %, total +0.26 %; 844 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.411 (below 1), 311 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b2.e2_choppy-calm-edge-continuation_1d`
Measure: `measure.py`
