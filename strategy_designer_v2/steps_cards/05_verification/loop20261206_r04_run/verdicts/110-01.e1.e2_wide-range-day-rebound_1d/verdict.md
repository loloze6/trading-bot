---
plan: 110-01.e1.e2_wide-range-day-rebound_1d
idea: 110-01.e1.e2_wide-range-day-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2733 of 2733; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar forward return minus coin drift on recorded forecast, falling agitated grid bars: 0.00165717; slope t, day-clustered (cases on the same day summed): 0.754433 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; between is inconclusive; at least 50 independent days)
- Supporting check: mean 10-bar excess return over drift, grid cases with forecast above the regime-grid median: 0.0114393, passed: True
- Counts: independent days of regime grid cases: 89, regime grid cases: 259
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.754 (below 1), 89 cases (30 needed).
- Reading: Drift is each coin's mean 10-bar return over the grid positions of all its windows, the sample and the median are the falling agitated grid bars (read from regime_trend/regime_agitation), the slope t uses day-summed score contributions with a G/(G-1) correction, and the plan's 50-day minimum, when unmet, gives 'not observable' as the workflow requires.
- Size: unusual move +0.08 % (t 0.07, the cases of one day together: 169 days) per case over 10 bars, 0.001 of the coin's usual move (16.90 %); normal drift in its direction +1.02 %, total +1.09 %; 295 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.754 (below 1), 89 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/110-01.e1.e2_wide-range-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-01.e1.e2_wide-range-day-rebound_1d`
Measure: `measure.py`
