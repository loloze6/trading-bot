---
plan: 077-01_choppy-agitated-wide-low-close-rebound_1d
idea: 077-01_choppy-agitated-wide-low-close-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (231 of 231; 90 % needed).
Evidence:
- Main measure: mean next-day excess return on case bars (forecast > 0): 0.00963187; t of the mean, clustered by day: 1.49342 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: slope of next-day excess on forecast size: 0.00240419, passed: True
- Counts: distinct case days: 157, cases: 227
- Decided by: The day-clustered t lies between -2 and 2.
- Reading: Wide is recomputed as (high-low) over the mean (high-low) of the last 30 bars including the current one and close location as (close-low)/(high-low), and active bars of a window's first 29 bars (where the 30-bar mean cannot be formed inside the window) are left out of the agreement; cases are all bars with forecast > 0 (horizon 1 bar, so every bar is on the grid), the coin's mean is over all its 1-bar returns in all windows, the day-clustered t sums deviations per UTC day with a G/(G-1) correction, the slope is OLS of excess on the forecast value, and the plan's 'fewer than 30 distinct case days' minimum is reported as not observable.
- Size: unusual move +0.90 % (t 1.29, the cases of one day together: 148 days) per case over 1 bars, 0.183 of the coin's usual move (4.82 %); normal drift in its direction +0.15 %, total +1.04 %; 206 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.493 (not below 1), 157 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-01_choppy-agitated-wide-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-01_choppy-agitated-wide-low-close-rebound_1d`
Measure: `measure.py`
