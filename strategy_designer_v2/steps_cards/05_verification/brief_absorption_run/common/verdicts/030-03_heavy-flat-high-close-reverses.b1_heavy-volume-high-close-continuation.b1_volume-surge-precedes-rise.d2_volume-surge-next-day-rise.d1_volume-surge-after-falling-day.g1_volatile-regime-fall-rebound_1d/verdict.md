---
plan: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d
idea: 030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of next-day excess return on forecast (forecast > 0): 0.000373429; OLS t of slope: 6.495 (threshold: slope > 0 with t >= 2 confirms; slope < 0 with t <= -2 rejects; |t| < 2 inconclusive)
- Supporting check: mean next-day excess return over top third of positive forecasts > 0: 0.00330002, passed: True
- Counts: bars with forecast > 0: 25147, top-third bars: 8383
- Decided by: The slope is positive with t >= 2 and the top-third mean excess return is above 0.
- Reading: Coin mean daily return is the mean of close[t+1]/close[t]-1 over every bar of all the coin's windows; the slope's t is the ordinary OLS t; the top third is the pooled positive-forecast bars with forecast at or above the pooled 2/3 quantile; the 300-bar minimum counts positive-forecast bars with a next-day return and, as a minimum count, gives 'not observable'.
- Size: unusual move +0.05 % (t 0.46, the cases of one day together: 2544 days) per case over 1 bars, 0.010 of the coin's usual move (5.35 %); normal drift in its direction +0.12 %, total +0.18 %; 16130 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/brief_absorption_run/plans/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/brief_absorption_run/common/backtests/030-03_heavy-flat-high-close-reverses.b1_heavy-volume-high-close-continuation.b1_volume-surge-precedes-rise.d2_volume-surge-next-day-rise.d1_volume-surge-after-falling-day.g1_volatile-regime-fall-rebound_1d`
Measure: `measure.py`
