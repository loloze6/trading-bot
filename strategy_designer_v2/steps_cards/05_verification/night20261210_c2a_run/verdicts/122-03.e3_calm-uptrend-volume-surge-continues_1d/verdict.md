---
plan: 122-03.e3_calm-uptrend-volume-surge-continues_1d
idea: 122-03.e3_calm-uptrend-volume-surge-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1367 of 1367; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar excess return on raw vol_excess (regime grid bars): 0.0188851; OLS slope t: 2.76839 (threshold: t >= 2 with positive check confirms; t <= -2 rejects; else inconclusive)
- Supporting check: forecast-weighted mean excess 3-bar return on grid bars with forecast > 0: 0.00904761, passed: True
- Counts: regime grid cases: 975, regime grid cases at forecast > 0: 449
- Decided by: The slope's t is 2 or more and the forecast-weighted excess return is above 0 (confirm rule).
- Reading: Regime bars are regime_trend 'rising' and regime_agitation 'calm' at the grid bar; the coin's mean 3-bar return is taken on the non-overlapping grid of all its windows; cases need the recorded vol_excess and a 3-bar return inside the window; the plan's minimum counts, if unmet, give 'not observable'.
- Size: unusual move +0.62 % (t 0.89, the cases of one day together: 213 days) per case over 3 bars, 0.061 of the coin's usual move (8.73 %); normal drift in its direction +0.44 %, total +1.06 %; 243 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.007468 on the check half (2022 onward) against +0.01889 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-03.e3_calm-uptrend-volume-surge-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/122-03.e3_calm-uptrend-volume-surge-continues_1d`
Measure: `measure.py`
