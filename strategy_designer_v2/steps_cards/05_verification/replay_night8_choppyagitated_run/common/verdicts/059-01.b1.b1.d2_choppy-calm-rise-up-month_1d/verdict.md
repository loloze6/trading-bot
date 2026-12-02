---
plan: 059-01.b1.b1.d2_choppy-calm-rise-up-month_1d
idea: 059-01.b1.b1.d2_choppy-calm-rise-up-month
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1733 of 1733; 90 % needed).
Evidence:
- Main measure: mean unusual 14-bar move of the cases (return minus coin's normal 14-bar drift): 0.0327995; t of the mean, cases of one day together: 1.94001 (threshold: mean > 0 with day-clustered t >= 2 to confirm; t <= -2 rejects)
- Supporting check: OLS slope of drift-adjusted 14-bar forward return on forecast, grid cells with forecast > 0: 0.00377931, passed: True
- Counts: cases: 251, distinct days: 183, grid cells with forecast > 0: 120
- Decided by: Neither rule met: the main t is between -2 and 2, or the main measure is positive with a slope at or below 0 that is not significant.
- Reading: A case is the first bar of each non-overlapping 14-bar grid cell (positions 0,14,... per window) where the long forecast rises at least 2 points above its lowest level since its last bet (from 0 after a flat), kept only when 14 bars follow it in the window; the normal drift is the coin's mean 14-bar grid return over all its windows; the main t sums deviations per signal day (with a G/(G-1) factor); the supporting check reads the forecast on each grid cell's first bar, passes when the OLS slope is above 0, and its t is the ordinary OLS slope t; the 30-day return in the situation check is read from prices, or from the detector's 'trending' slot on a window's first 30 bars.
- Size: unusual move +3.28 % (t 1.95, the cases of one day together: 183 days) per case over 14 bars, 0.161 of the coin's usual move (17.89 %); normal drift in its direction +1.63 %, total +4.91 %; 251 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.940 (not below 1), 251 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d2_choppy-calm-rise-up-month_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d2_choppy-calm-rise-up-month_1d`
Measure: `measure.py`
