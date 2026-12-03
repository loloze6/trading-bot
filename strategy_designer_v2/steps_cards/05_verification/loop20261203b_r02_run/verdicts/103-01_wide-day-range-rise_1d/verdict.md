---
plan: 103-01_wide-day-range-rise_1d
idea: 103-01_wide-day-range-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: slope t of 5-bar excess return on forecast, grid bars in choppy calm: 0.00115304; OLS slope t, day-clustered: 1.61849 (threshold: confirm if t >= 2 and check passes; reject if t <= -2; else inconclusive)
- Supporting check: mean excess 5-bar return on grid bars with forecast > 0 above 0: 0.00436011, passed: True
- Counts: independent day-cases on the grid in the regime: 257, cases with forecast > 0 (day-cases): 157, grid bars with forecast > 0: 268
- Decided by: The slope's t is between -2 and 2.
- Reading: Summing one day's bars into one case is read as a day-clustered standard error for the slope (residual x regressor summed per day, G/(G-1) correction), the coin mean 5-bar return is taken on the same non-overlapping grid over all its windows and regimes, and the minimum of 30 cases with forecast > 0 is counted in distinct days like the 100 independent day-cases.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.618 (not below 1), 157 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01_wide-day-range-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01_wide-day-range-rise_1d`
Measure: `measure.py`
