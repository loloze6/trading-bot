---
plan: 063-01.d2_rising-calm-big-day_1d
idea: 063-01.d2_rising-calm-big-day
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-day forward return on forecast, rising calm, forecast > 0: 0.00165998; day-clustered t of slope: 1.24923 (threshold: t >= 2 confirms (with check), t <= -2 rejects, else inconclusive)
- Supporting check: forecast-weighted mean excess 5-day return > 0: 0.0149653, passed: True
- Counts: cases: 301, distinct days: 166
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0,5,10,... of each window, with a 5-bar forward close in the window) where regime_trend is 'rising', regime_agitation is 'calm' and forecast > 0; the coin's mean is the mean 5-day return on the same grid over all its windows; the slope is OLS with intercept and its t uses a day-clustered sandwich variance without small-sample correction; a day is the UTC date of the bar.
- Size: unusual move +0.41 % (t 0.72, the cases of one day together: 366 days) per case over 5 bars, 0.014 of the coin's usual move (10.58 %); normal drift in its direction +0.86 %, total +1.27 %; 579 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.249 (not below 1), 301 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/063-01.d2_rising-calm-big-day_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/063-01.d2_rising-calm-big-day_1d`
Measure: `measure.py`
