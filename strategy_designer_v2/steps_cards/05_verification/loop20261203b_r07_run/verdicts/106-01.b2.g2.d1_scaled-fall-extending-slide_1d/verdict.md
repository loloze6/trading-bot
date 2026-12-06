---
plan: 106-01.b2.g2.d1_scaled-fall-extending-slide_1d
idea: 106-01.b2.g2.d1_scaled-fall-extending-slide
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (499 of 499; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 2-bar forward return on the forecast: 0.00063852; OLS slope t: 0.796015 (threshold: confirm if t >= 2 (with weighted mean excess > 0); reject if t <= -2)
- Supporting check: forecast-weighted mean excess 2-bar return > 0: 0.00367369, passed: True
- Counts: grid cases with a forecast above 0: 245
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.796 (below 1), 245 cases (30 needed).
- Reading: Bars where the situation cannot be determined inside a window (no close 11 bars back) are left out of the agreement share; the coin's mean 2-bar return is taken on the same non-overlapping grid (positions 0, 2, 4, ... of each window) over all its windows; the t is the ordinary OLS slope t; the plan's 'fewer than 50 cases' is reported as 'not observable' per the workflow rule.
- Size: unusual move +0.68 % (t 1.24, the cases of one day together: 244 days) per case over 2 bars, 0.101 of the coin's usual move (6.86 %); normal drift in its direction +0.33 %, total +1.01 %; 323 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.796 (below 1), 245 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2.d1_scaled-fall-extending-slide_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2.d1_scaled-fall-extending-slide_1d`
Measure: `measure.py`
