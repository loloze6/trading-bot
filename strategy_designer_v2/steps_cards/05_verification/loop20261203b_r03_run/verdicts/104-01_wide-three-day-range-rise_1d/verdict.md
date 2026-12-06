---
plan: 104-01_wide-three-day-range-rise_1d
idea: 104-01_wide-three-day-range-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: upper-half minus lower-half mean excess 5-bar return (forecast split at regime cases' median): 0.0124417; Welch t: 1.22923 (threshold: confirm Welch t >= 2; reject Welch t <= -2; otherwise inconclusive; at least 30 grid cases in each half)
- Supporting check: none
- Counts: grid cases in upper half: 279, grid cases in lower half: 280, regime grid cases: 559
- Decided by: Welch t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The median is taken over the forecasts of the rising-agitated grid cases pooled across all coins and windows, each coin's mean 5-bar return is its pooled non-overlapping-grid mean over all its windows, and the situation check counts an active bar as agreeing when the raw range ratio (recomputed from prices where not recorded) is positive and the forecast is long.
- Size: unusual move -0.11 % (t -0.12, the cases of one day together: 293 days) per case over 5 bars, -0.001 of the coin's usual move (11.22 %); normal drift in its direction +0.55 %, total +0.44 %; 443 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.229 (not below 1), 279 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-01_wide-three-day-range-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-01_wide-three-day-range-rise_1d`
Measure: `measure.py`
