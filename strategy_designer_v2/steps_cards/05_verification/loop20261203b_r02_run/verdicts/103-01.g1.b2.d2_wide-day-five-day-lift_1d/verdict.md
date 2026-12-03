---
plan: 103-01.g1.b2.d2_wide-day-five-day-lift_1d
idea: 103-01.g1.b2.d2_wide-day-five-day-lift
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-day excess return on the raw range multiple (days pooled): 0.0143121; OLS slope t: 1.53775 (threshold: confirm if t >= 2 with wide-minus-narrow difference > 0; reject if t <= -2)
- Supporting check: mean excess 5-day return, forecast > 0 minus forecast = 0 (Welch t 2.119): 0.0179934, passed: True
- Counts: independent grid cases (days): 257, independent grid cases with forecast > 0 (days): 157, grid cases before pooling: 537
- Decided by: The slope's t is between -2 and 2.
- Reading: The grid holds the window's bars at positions 0, 5, 10, ... where wide_day is recorded; the coin's mean 5-day return is taken on the same grid over all bars of all its windows; 'cases of the same day pooled into one' is read as averaging the range multiple and the excess return per UTC day before the OLS, and the independent cases (all and with forecast > 0) are counted as those distinct days, while the supporting Welch comparison uses the grid cases unpooled.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.538 (not below 1), 157 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.g1.b2.d2_wide-day-five-day-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.g1.b2.d2_wide-day-five-day-lift_1d`
Measure: `measure.py`
