---
plan: 103-01.b1_wide-day-lift-more-coins_1d
idea: 103-01.b1_wide-day-lift-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 5-bar return on in-regime grid bars with forecast > 0: 0.00683687; t of the weighted mean, clustered by day: 0.694143 (threshold: confirm if t >= 2 (with positive Spearman); reject if t <= -2)
- Supporting check: Spearman(forecast, excess 5-bar return) over all in-regime grid bars > 0: 0.0826951, passed: True
- Counts: forecast-positive grid cases: 268, distinct days: 157, in-regime grid bars: 537
- Decided by: The t of the forecast-weighted mean excess 5-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.694 (below 1), 268 cases (30 needed).
- Reading: The coin's mean 5-bar return is taken over all its grid bars in all windows (in and out of regime), the t uses the forecast-weighted deviations summed per UTC day with a D/(D-1) correction, and the minimum 'fewer than 30 cases on fewer than 20 days' is read as requiring both at least 30 cases and at least 20 distinct days, a shortfall giving 'not observable'.
- Size: unusual move -0.28 % (t -0.48, the cases of one day together: 335 days) per case over 5 bars, -0.035 of the coin's usual move (11.34 %); normal drift in its direction +0.54 %, total +0.26 %; 468 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.694 (below 1), 268 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-01.b1_wide-day-lift-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-01.b1_wide-day-lift-more-coins_1d`
Measure: `measure.py`
