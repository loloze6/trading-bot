---
plan: 103-02_down-day-low-close-rebound_1d
idea: 103-02_down-day-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1071 of 1071; 90 % needed).
Evidence:
- Main measure: slope of excess next-day return on forecast (forecast > 0 bars, pooled): 0.000572484; slope t, cases summed per day: 1.15608 (threshold: slope t >= 2 confirms (with top-third mean > 0); t <= -2 rejects; between is inconclusive)
- Supporting check: top-third forecast mean excess next-day return > 0: 0.00842798, passed: True
- Counts: down-day cases in the regime: 1058, distinct days: 698, forecast > 0 bars measured: 1062, days in the regression: 701
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation check on active bars whose prior close is in the same window (a window's first bar is left out); main measure on all forecast > 0 bars with a next close in the window, excess return against the coin's mean next-day return over all its windows, slope t with residual scores summed per UTC day (clustered, G/(G-1) correction); cases counted as those bars that are down days with regime_trend 'choppy' and regime_agitation 'agitated'; top third = forecast at or above its 2/3 quantile.
- Size: unusual move +0.39 % (t 1.53, the cases of one day together: 528 days) per case over 1 bars, 0.086 of the coin's usual move (4.73 %); normal drift in its direction +0.18 %, total +0.56 %; 759 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.156 (not below 1), 1058 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/103-02_down-day-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/103-02_down-day-low-close-rebound_1d`
Measure: `measure.py`
