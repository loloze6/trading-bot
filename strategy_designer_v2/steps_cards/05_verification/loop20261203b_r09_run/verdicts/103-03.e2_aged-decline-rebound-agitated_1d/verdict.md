---
plan: 103-03.e2_aged-decline-rebound-agitated_1d
idea: 103-03.e2_aged-decline-rebound-agitated
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: slope of 5-bar forward excess return (minus holding) on forecast, in-regime bars, non-overlapping grid: -0.000240352; OLS t, errors clustered by day: -0.24431 (threshold: confirm: slope > 0 with day-clustered t >= 2 on >= 60 cases; reject: slope < 0 with t <= -2 on >= 60 cases)
- Supporting check: forecast coefficient with 90-day depth control (positive, t >= 2): -1.02209, passed: False
- Counts: non-overlapping in-regime cases: 410, in-regime days: 184, supporting-check cases (depth available): 144
- Decided by: The main t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.244 (below 1), 144 cases (30 needed).
- Reading: Situation = raw below_age value < 0 (close below its 200-day SMA) with forecast > 0, and missing raw values count as disagreement; in-regime = regime_trend 'falling' and regime_agitation 'agitated' on grid bars 0,5,10,... of each window, with all coins pooled and in-regime bars with forecast 0 kept; the regression has an intercept, and the clustered-by-day t uses the Stata G/(G-1)*(N-1)/(N-K) correction; holding is each coin's mean non-overlapping 5-bar return over all its windows; depth is 100*(max of the last 90 closes inside the window, including the bar, minus close)/that max, left missing (so the row is dropped from the supporting regression) when fewer than 90 closes exist in the window.
- Size: unusual move +0.03 % (t 0.04, the cases of one day together: 107 days) per case over 5 bars, 0.020 of the coin's usual move (10.55 %); normal drift in its direction +0.17 %, total +0.20 %; 137 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.244 (below 1), 144 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/103-03.e2_aged-decline-rebound-agitated_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/103-03.e2_aged-decline-rebound-agitated_1d`
Measure: `measure.py`
