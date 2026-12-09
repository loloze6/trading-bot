---
plan: 114-01.b1.b1_smooth-rise-in-rising-markets_1d
idea: 114-01.b1.b1_smooth-rise-in-rising-markets
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (6917 of 6917; 90 % needed).
Evidence:
- Main measure: slope of next 14-bar excess return on forecast, rising-regime grid bars: 0.00377251; slope t, day-clustered: 1.65848 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases with a positive forecast: 450, distinct days: 201
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation = raw 28-day efficiency-weighted return > 0 with a long forecast (raw value recomputed from closes only where unrecorded); the slope is OLS over all rising-regime grid cases with a valid 14-bar return (forecast 0 included), its t uses a day-clustered standard error (per-case score (x - mean x) x residual summed per day, small-sample factor G/(G-1)); the coin's mean 14-bar return is taken on the 14-bar grid of all its windows in every regime; distinct days are those of the cases in the slope; the plan's case minimums are treated as minimum counts (not observable).
- Size: unusual move +3.34 % (t 2.03, the cases of one day together: 359 days) per case over 14 bars, 0.142 of the coin's usual move (19.88 %); normal drift in its direction +2.43 %, total +5.77 %; 482 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.658 (not below 1), 450 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-01.b1.b1_smooth-rise-in-rising-markets_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-01.b1.b1_smooth-rise-in-rising-markets_1d`
Measure: `measure.py`
