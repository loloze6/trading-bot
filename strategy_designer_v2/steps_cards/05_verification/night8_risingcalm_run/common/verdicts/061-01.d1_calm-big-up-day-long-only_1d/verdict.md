---
plan: 061-01.d1_calm-big-up-day-long-only_1d
idea: 061-01.d1_calm-big-up-day-long-only
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 5-bar excess return on forecast (calm grid bars), t clustered by date: 0.00149636; date-clustered OLS slope t: 2.44237 (threshold: t >= 2 confirms (with check mean > 0); t <= -2 rejects; between is inconclusive)
- Supporting check: mean 5-bar excess return over grid bars with forecast > 0: 0.00643982, passed: True
- Counts: grid bars with forecast > 0: 2221, calm grid bars: 4411, dates (clusters): 638
- Decided by: The slope's t is 2 or more and the mean excess return over forecast > 0 grid bars is above 0.
- Reading: Calm = regime 'unknown' (not the 'chop' veto) at bar t; the normal 5-bar drift is each coin's mean 5-bar return over all its non-overlapping grid bars in all windows (all regimes); the regression pools all coins with an intercept and CR1 date-clustered errors; the 100 minimum counts calm grid bars with forecast > 0 and, unmet, gives 'not observable'.
- Size: unusual move +0.13 % (t 0.36, the cases of one day together: 1266 days) per case over 5 bars, 0.010 of the coin's usual move (11.57 %); normal drift in its direction +0.54 %, total +0.67 %; 4273 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night8_risingcalm_run/plans/061-01.d1_calm-big-up-day-long-only_1d.md`
Record: `steps_cards/04_backtest/night8_risingcalm_run/common/backtests/061-01.d1_calm-big-up-day-long-only_1d`
Measure: `measure.py`
