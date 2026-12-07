---
plan: 103-02.d1.b1_wide-day-uptrend-more-coins_1d
idea: 103-02.d1.b1_wide-day-uptrend-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2327 of 2327; 90 % needed).
Evidence:
- Main measure: slope of 5-bar forward return minus coin drift on the forecast: -0.00101777; OLS slope t, clustered by day: -0.552822 (threshold: confirm: slope > 0 with t >= 2 and down-close slope > 0; reject: slope < 0 with t <= -2)
- Supporting check: slope on down-close cases above 0: -0.00155505, passed: False
- Counts: non-overlapping cases in the condition: 470, down-close cases: 203, days with cases: 223
- Decided by: The main t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.553 (below 1), 203 cases (30 needed).
- Reading: Situation checked on active bars where the close 20 bars earlier lies in the same window (close/close[-20]-1 > 0 and forecast > 0; 443 earlier active bars left out); drift is the mean of each coin's non-overlapping 5-bar returns on the window grids over all its windows; the slope is an OLS with intercept of drift-adjusted 5-bar returns on the forecast, its t clustered by calendar day (scores summed per day, small-sample factor G/(G-1)*(N-1)/(N-2)); down-close cases are grid cases with close below the previous close in the same window.
- Size: unusual move +0.09 % (t 0.11, the cases of one day together: 397 days) per case over 5 bars, 0.014 of the coin's usual move (11.90 %); normal drift in its direction +0.71 %, total +0.80 %; 564 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.553 (below 1), 203 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-02.d1.b1_wide-day-uptrend-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d1.b1_wide-day-uptrend-more-coins_1d`
Measure: `measure.py`
