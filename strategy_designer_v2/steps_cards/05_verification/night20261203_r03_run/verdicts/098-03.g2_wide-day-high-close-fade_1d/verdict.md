---
plan: 098-03.g2_wide-day-high-close-fade_1d
idea: 098-03.g2_wide-day-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (867 of 867; 90 % needed).
Evidence:
- Main measure: t of the slope of excess 2-bar return on abs(forecast), deviations summed per day: 0.000795497; slope t, day-clustered: 1.14072 (threshold: confirm if t <= -2 (with mean excess <= 0); reject if t >= +2; otherwise inconclusive)
- Supporting check: mean excess 2-bar return over all cases <= 0: -0.00128582, passed: True
- Counts: independent case-days: 274, cases: 420
- Decided by: The slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -1.141 (below 1), 274 cases (30 needed).
- Reading: Close location is (high - close) / (high - low) with a zero-range day not in the situation; the slope's t uses an OLS slope with a day-clustered standard error (each day's sum of (x - mean x) x residual, small-sample factor G/(G-1)); holding is each coin's mean 2-bar return over the non-overlapping grid of all its windows; a day is the UTC date of the case bar; and fewer than 40 case-days is reported as not observable.
- Size: unusual move -0.15 % (t -0.51, the cases of one day together: 445 days) per case over 2 bars, -0.007 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.43 %; 682 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.141 (below 1), 274 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-03.g2_wide-day-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-03.g2_wide-day-high-close-fade_1d`
Measure: `measure.py`
