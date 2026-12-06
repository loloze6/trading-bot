---
plan: 103-02.d1.e1.d2_wide-day-scaled-by-trend_1d
idea: 103-02.d1.e1.d2_wide-day-scaled-by-trend
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (702 of 702; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 3-bar forward return on forecast (regime grid bars, pooled): 0.00057209; OLS slope t: 1.33736 (threshold: confirm: slope > 0 with t >= 2.0 and positive forecast-weighted mean; reject: slope < 0 with t <= -2.0)
- Supporting check: forecast-weighted mean excess 3-bar return, forecast > 0: 0.00439751, passed: True
- Counts: regime grid bars: 929, grid cases with forecast > 0: 229
- Decided by: The slope's t lies between -2.0 and 2.0.
- Reading: Situation bars are those whose recorded raw component value is > 0 (wide day times positive excess 20-day rise), side long; a missing raw value on an active bar counts as disagreement; regime grid bars are grid bars with regime_trend 'rising' and regime_agitation 'agitated' (forecast 0 included), the coin's mean 3-bar return is the mean over all its non-overlapping grid returns in all windows, and the supporting check and its count use regime grid bars with forecast > 0.
- Size: unusual move +0.87 % (t 1.00, the cases of one day together: 139 days) per case over 3 bars, 0.125 of the coin's usual move (8.25 %); normal drift in its direction +0.36 %, total +1.24 %; 163 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.337 (not below 1), 229 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1.d2_wide-day-scaled-by-trend_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e1.d2_wide-day-scaled-by-trend_1d`
Measure: `measure.py`
