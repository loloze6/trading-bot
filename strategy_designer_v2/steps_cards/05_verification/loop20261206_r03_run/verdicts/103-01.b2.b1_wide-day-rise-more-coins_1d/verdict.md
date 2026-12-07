---
plan: 103-01.b2.b1_wide-day-rise-more-coins_1d
idea: 103-01.b2.b1_wide-day-rise-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1568 of 1568; 90 % needed).
Evidence:
- Main measure: cluster-by-day t of the slope of 3-day excess return on forecast, in-regime grid bars: 0.000629216; slope t, day-clustered: 1.04411 (threshold: confirm: t >= 2 with down-close check mean > 0; reject: t <= -2; otherwise inconclusive)
- Supporting check: mean 3-day excess return, forecast > 0 and down-close grid bars: -0.000577283, passed: False
- Counts: in-regime grid cases: 1373, cases with forecast above 0: 509, forecast above 0 on down-close days: 247, days the in-regime cases fall on: 591
- Decided by: The slope's t is between -2 and 2.
- Reading: The situation is a recorded (or, where missing, price-recomputed) raw range expansion above 0 with a positive forecast; the grid is positions 0,3,6,... of each window keeping bars with a full 3-bar forward return, the coin's mean 3-day return is taken over all its grid bars in all windows, 'cases of the same day summed into one' is read as OLS with day-clustered standard errors (G/(G-1) correction), the supporting check uses the in-regime grid sample with the prior close inside the window, and unmet minimum counts give 'not observable'.
- Size: unusual move +0.56 % (t 1.02, the cases of one day together: 445 days) per case over 3 bars, 0.066 of the coin's usual move (8.79 %); normal drift in its direction +0.40 %, total +0.96 %; 715 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.044 (not below 1), 509 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-01.b2.b1_wide-day-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-01.b2.b1_wide-day-rise-more-coins_1d`
Measure: `measure.py`
