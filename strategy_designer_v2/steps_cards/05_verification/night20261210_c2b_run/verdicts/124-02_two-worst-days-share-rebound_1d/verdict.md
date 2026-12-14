---
plan: 124-02_two-worst-days-share-rebound_1d
idea: 124-02_two-worst-days-share-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1416 of 1416; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar forward excess return on forecast, pooled over coins, forecast>0 grid cases: -0.000963639; OLS slope t: -1.0528 (threshold: t >= 2 confirms (with supporting check passing), t <= -2 rejects, at least 30 cases)
- Supporting check: mean excess 5-bar return of forecast>0 cases minus regime bars with forecast 0: 0.0108022, passed: True
- Counts: cases with forecast > 0 on the grid: 279, regime bars with forecast 0 on the grid: 259
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.053 (below 1), 279 cases (30 needed).
- Reading: Situation is close[t] < close[t-10] inside the window (the recorded raw share > 0 on the first 10 bars of a window), long side; the coin's mean 5-bar return is taken over its non-overlapping grid bars of all windows; the slope is an OLS with intercept; 'regime bars' are bars with regime_trend 'falling' and regime_agitation 'agitated'; fewer than 30 cases is reported as 'not observable' per the minimum-count rule.
- Size: unusual move +0.36 % (t 0.61, the cases of one day together: 266 days) per case over 5 bars, 0.030 of the coin's usual move (11.59 %); normal drift in its direction +0.38 %, total +0.74 %; 363 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.053 (below 1), 279 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/124-02_two-worst-days-share-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/124-02_two-worst-days-share-rebound_1d`
Measure: `measure.py`
