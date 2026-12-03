---
plan: 064-01.g2_rising-agitated-volume-growth-fades_1d
idea: 064-01.g2_rising-agitated-volume-growth-fades
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: mean of (forecast/10) x (5-bar return minus coin's mean 5-bar return), on a non-overlapping 5-bar grid where forecast != 0, same-day cases summed: 0.00222165; t of the mean (same-day cases summed): 0.307789 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; otherwise inconclusive; fewer than 30 independent days -> not enough cases)
- Supporting check: none
- Counts: independent cases (days) in the regime: 320, cases (coin-bars on the grid): 740
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.308 (below 1), 320 cases (30 needed).
- Reading: The sample is the grid bars (positions 0,5,10,... of each window with a full 5-bar return inside it) where the forecast is not 0, the coin's mean 5-bar return is taken on the same non-overlapping grid over all its windows, the value is the mean product per case and its t is the ordinary t of the per-day sums of the products.
- Size: unusual move +0.11 % (t 0.16, the cases of one day together: 322 days) per case over 5 bars, -0.004 of the coin's usual move (11.18 %); normal drift in its direction +0.18 %, total +0.29 %; 396 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.308 (below 1), 320 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2_rising-agitated-volume-growth-fades_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2_rising-agitated-volume-growth-fades_1d`
Measure: `measure.py`
