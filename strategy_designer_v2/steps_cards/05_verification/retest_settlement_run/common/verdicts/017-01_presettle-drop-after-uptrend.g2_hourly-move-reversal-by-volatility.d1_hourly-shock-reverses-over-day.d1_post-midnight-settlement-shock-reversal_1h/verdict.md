---
plan: 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal_1h
idea: 017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of drift-adjusted 24-bar return on forecast: 0.000214218; OLS slope t: 7.95369 (threshold: confirm: slope > 0 with t >= 2 (and supporting check > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean sign(forecast) x drift-adjusted 24-bar return, |forecast| >= 10: 0.00334708, passed: True
- Counts: cases pooled over coins and windows: 33607, cases with |forecast| >= 10: 15524
- Decided by: The slope is positive with t >= 2 and the mean signed drift-adjusted return over |forecast| >= 10 is above 0.
- Reading: Cases are the first mean_reversion bar with non-zero forecast per coin per UTC day, the forward return is close 24 rows later in the same window, the drift is the coin's mean 24-bar return on each window's non-overlapping grid pooled over all windows, and the slope is from an OLS with intercept.
- Size: unusual move +0.26 % (t 4.21, the cases of one day together: 3815 days) per case over 24 bars, 0.049 of the coin's usual move (5.44 %); normal drift in its direction +0.00 %, total +0.26 %; 29584 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_settlement_run/plans/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal_1h.md`
Record: `steps_cards/04_backtest/retest_settlement_run/common/backtests/017-01_presettle-drop-after-uptrend.g2_hourly-move-reversal-by-volatility.d1_hourly-shock-reverses-over-day.d1_post-midnight-settlement-shock-reversal_1h`
Measure: `measure.py`
