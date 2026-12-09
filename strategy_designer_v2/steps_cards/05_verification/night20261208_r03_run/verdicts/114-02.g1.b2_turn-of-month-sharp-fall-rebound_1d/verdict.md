---
plan: 114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d
idea: 114-02.g1.b2_turn-of-month-sharp-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (240 of 240; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-bar excess return over the coin's mean daily return: -0.00365701; day-clustered t of the weighted mean: -0.426843 (threshold: confirm: t >= 2 with >= 100 cases on >= 50 days and supporting check passed; reject: t <= -2)
- Supporting check: unweighted mean excess return, upper half of forecasts minus lower half: -0.00796412, passed: False
- Counts: cases: 221, distinct days: 109
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.427 (below 1), 221 cases (30 needed).
- Reading: A case is a bar with forecast > 0, regime_trend 'rising' and regime_agitation 'agitated', and a next bar in the same window; the fall in the situation check is a non-zero raw scaled_fall (or a lower close where it is not recorded); the forecast halves split at the cases' median forecast (upper: >= median, lower: < median); the day-clustered t sums the weighted deviations of one UTC day's cases, with a K/(K-1) correction over K days.
- Size: unusual move -0.34 % (t -0.41, the cases of one day together: 85 days) per case over 1 bars, -0.070 of the coin's usual move (5.19 %); normal drift in its direction +0.11 %, total -0.23 %; 162 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.427 (below 1), 221 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1.b2_turn-of-month-sharp-fall-rebound_1d`
Measure: `measure.py`
