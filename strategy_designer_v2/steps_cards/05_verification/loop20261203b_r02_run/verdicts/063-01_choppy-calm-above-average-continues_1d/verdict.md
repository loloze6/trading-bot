---
plan: 063-01_choppy-calm-above-average-continues_1d
idea: 063-01_choppy-calm-above-average-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1432 of 1432; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x excess 10-bar return on in-regime grid cases with forecast > 0: 0.0234863; t of the mean, cases summed per day: 0.794415 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; at least 100 cases)
- Supporting check: OLS slope of excess 10-bar return on forecast: 0.0020295, passed: True
- Counts: cases: 132, days: 72
- Decided by: t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.794 (below 1), 132 cases (30 needed).
- Reading: Cases are grid bars (positions 0,10,20,... of each window) with a full 10-bar forward return in the window, regime read as regime_trend 'choppy' and regime_agitation 'calm'; the coin's mean 10-bar return is taken on the same grid over all its windows; the value is the mean over cases and its t sums the cases' deviations from that mean per UTC day (with a D/(D-1) correction); the 100-case minimum counts cases, not days.
- Size: unusual move +0.84 % (t 0.64, the cases of one day together: 161 days) per case over 10 bars, 0.022 of the coin's usual move (15.75 %); normal drift in its direction +0.97 %, total +1.81 %; 204 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.794 (below 1), 132 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/063-01_choppy-calm-above-average-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/063-01_choppy-calm-above-average-continues_1d`
Measure: `measure.py`
