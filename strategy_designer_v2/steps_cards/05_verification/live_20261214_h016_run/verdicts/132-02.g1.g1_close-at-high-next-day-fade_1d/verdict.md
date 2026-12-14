---
plan: 132-02.g1.g1_close-at-high-next-day-fade_1d
idea: 132-02.g1.g1_close-at-high-next-day-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1707 of 1707; 90 % needed).
Evidence:
- Main measure: top-minus-bottom tercile (by close location) mean next-day excess return: -0.0052338; Welch t: -1.78883 (threshold: Welch t <= -2 with top-third mean < 0 confirms; t >= +2 rejects; otherwise inconclusive; >= 100 coin-days per tercile)
- Supporting check: top-third mean next-day excess return below 0: -0.00354594, passed: True
- Counts: top tercile coin-days: 565, bottom tercile coin-days: 565
- Decided by: Welch t lies between -2 and +2 (inconclusive rule).
- Reading: Terciles are cut on the raw close location (the plan's ranked quantity, equivalent to |forecast| ranking) pooled over all coins' in-regime coin-days with forecast < 0, by sorted rank with n//3 cases in each of the top and bottom thirds; the situation is a close above the day's low (close location > 0) on the short side; the plan's 'at least 100 per tercile' minimum is applied as 'not observable'.
- Size: unusual move +0.09 % (t 0.39, the cases of one day together: 512 days) per case over 1 bars, 0.020 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total -0.06 %; 744 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.789 (not below 1), 565 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-02.g1.g1_close-at-high-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02.g1.g1_close-at-high-next-day-fade_1d`
Measure: `measure.py`
