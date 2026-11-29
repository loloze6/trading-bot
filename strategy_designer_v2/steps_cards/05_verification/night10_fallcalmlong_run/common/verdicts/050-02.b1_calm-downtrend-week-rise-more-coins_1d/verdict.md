---
plan: 050-02.b1_calm-downtrend-week-rise-more-coins_1d
idea: 050-02.b1_calm-downtrend-week-rise-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-day move on forecast > 0 cases (non-overlapping grid): 0.00652902; t of the mean, cases of one day taken together: 1.51411 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: upper-minus-lower half (by coin's median forecast) mean unusual 3-day move: 0.00770764, passed: True
- Counts: distinct case days: 344, cases: 1169
- Decided by: main-measure result meets neither the confirm nor the reject rule (t between -2 and 2 or sign/threshold not met).
- Reading: cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a 3-bar return inside the window, the drift is the coin's mean grid 3-bar return over all its windows, the halves split each coin's case forecasts at their median with ties at the median put in the lower half, and the 30-day minimum is treated as 'not observable'.
- Size: unusual move +0.60 % (t 1.66, the cases of one day together: 564 days) per case over 3 bars, 0.067 of the coin's usual move (8.47 %); normal drift in its direction +0.26 %, total +0.87 %; 1271 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.514 (not below 1), 344 cases (30 needed)
Plan: `steps_cards/03_test_plan/night10_fallcalmlong_run/plans/050-02.b1_calm-downtrend-week-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/night10_fallcalmlong_run/common/backtests/050-02.b1_calm-downtrend-week-rise-more-coins_1d`
Measure: `measure.py`
