---
plan: 104-01.b1_wide-three-day-range-more-coins_1d
idea: 104-01.b1_wide-three-day-range-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3359 of 3359; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return on forecast, in-regime grid cases: 0.00256403; slope t, cases of one day summed: 1.45311 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 100 independent cases)
- Supporting check: none
- Counts: cases: 654, independent cases (days): 286
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Cases of the same day are summed through a day-clustered standard error of the OLS slope (per-day sums of x-deviation times residual, with a G/(G-1) correction), and the 100 minimum is read on the independent cases, i.e. the distinct days the cases fall on.
- Size: unusual move +0.03 % (t 0.04, the cases of one day together: 361 days) per case over 5 bars, 0.011 of the coin's usual move (11.55 %); normal drift in its direction +0.80 %, total +0.83 %; 528 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.453 (not below 1), 286 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r06_run/plans/104-01.b1_wide-three-day-range-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r06_run/backtests/104-01.b1_wide-three-day-range-more-coins_1d`
Measure: `measure.py`
