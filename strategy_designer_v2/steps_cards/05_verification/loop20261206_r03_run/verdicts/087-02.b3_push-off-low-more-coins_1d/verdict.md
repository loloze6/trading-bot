---
plan: 087-02.b3_push-off-low-more-coins_1d
idea: 087-02.b3_push-off-low-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (658 of 658; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return over coin's holding mean, on grid bars with forecast > 0 (t with same-day cases summed): 0.00892511; t of the mean, same-day cases summed: 1.00804 (threshold: confirm: mean > 0 with t >= 2 over >= 30 independent days; reject: t <= -2 over >= 30 days)
- Supporting check: OLS slope of excess 3-bar return on forecast (t): -0.467851, passed: False
- Counts: independent days: 132, cases: 209
- Decided by: The main t lies between -2 and 2 over at least 30 days.
- Reading: The situation is checked as push (recorded last_history_value, recomputed from closes where missing) >= 2 usual moves with a positive forecast, the regime left to code; the main t uses the per-case mean with a standard error from deviations summed per day; the slope t is the ordinary OLS t of excess on forecast over all cases; fewer than 30 days is reported as not observable per the workflow's minimum-count rule.
- Size: unusual move +0.46 % (t 0.69, the cases of one day together: 218 days) per case over 3 bars, 0.060 of the coin's usual move (8.79 %); normal drift in its direction +0.41 %, total +0.87 %; 310 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.008 (not below 1), 209 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/087-02.b3_push-off-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b3_push-off-low-more-coins_1d`
Measure: `measure.py`
