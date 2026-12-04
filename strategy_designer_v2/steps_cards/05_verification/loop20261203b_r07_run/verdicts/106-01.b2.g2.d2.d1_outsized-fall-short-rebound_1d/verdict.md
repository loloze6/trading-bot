---
plan: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d
idea: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (970 of 970; 90 % needed).
Evidence:
- Main measure: slope of 3-bar unusual return on signal forecast: 0.00152844; slope t, clustered by day: 1.95842 (threshold: confirm: slope t >= 2 with mean unusual move > 0; reject: slope t <= -2)
- Supporting check: mean unusual move of the cases (long side): 0.00180886, passed: True
- Counts: cases: 515, distinct days: 377
- Decided by: The slope's t is between -2 and 2 (inconclusive rule).
- Reading: Cases are bets (forecast rise of at least 2 from its lowest long level since the last bet, reset at 0) on bars with regime_trend 'choppy' and regime_agitation 'agitated', the first such bet in each 3-bar grid cell (positions 0,3,6,... per window), dropped when close[t+3] is outside the window; normal drift is the coin's mean non-overlapping 3-bar return over all its windows pooled; the slope is OLS with intercept and its t uses a day-clustered standard error (G/(G-1) correction); minimum counts are read as at least 100 cases and at least 60 distinct days.
- Size: unusual move +0.18 % (t 0.38, the cases of one day together: 377 days) per case over 3 bars, 0.022 of the coin's usual move (8.56 %); normal drift in its direction +0.55 %, total +0.73 %; 515 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.958 (not below 1), 515 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2.d2.d1_outsized-fall-short-rebound_1d`
Measure: `measure.py`
