---
plan: 040-01_rising-swing-scaled-weeks-rise-continues_1d
idea: 040-01_rising-swing-scaled-weeks-rise-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (7290 of 7290; 90 % needed).
Evidence:
- Main measure: least-squares slope of 14-bar excess return on forecast (rising profile, forecast > 0, 14-bar grid): 0.00169057; slope t (day-clustered): 0.601112 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean excess 14-bar return of forecast > 0 grid cases > 0: 0.0280113, passed: True
- Counts: grid cases with forecast > 0: 506, distinct days: 114
- Decided by: The slope's |t| is below 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.601 (below 1), 506 cases (30 needed).
- Reading: Profile read as regime_trend == 'rising'; the coin's mean 14-bar return is taken over every non-overlapping grid cell of all its windows; the slope's t uses a day-clustered standard error (each day's summed (x - mean x) x residual products, with a G/(G-1) correction); a missing raw component value is recomputed from closes inside its window; the plan's minimum counts (100 cases, 50 days) give 'not observable' as the workflow requires.
- Size: unusual move +1.90 % (t 1.44, the cases of one day together: 398 days) per case over 14 bars, 0.059 of the coin's usual move (18.48 %); normal drift in its direction +2.44 %, total +4.34 %; 702 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.601 (below 1), 506 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/040-01_rising-swing-scaled-weeks-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/backtests/040-01_rising-swing-scaled-weeks-rise-continues_1d`
Measure: `measure.py`
