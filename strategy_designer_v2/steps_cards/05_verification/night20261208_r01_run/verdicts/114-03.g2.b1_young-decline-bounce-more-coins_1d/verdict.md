---
plan: 114-03.g2.b1_young-decline-bounce-more-coins_1d
idea: 114-03.g2.b1_young-decline-bounce-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (9030 of 9030; 90 % needed).
Evidence:
- Main measure: OLS slope t of drift-removed 10-bar forward return on forecast: 0.0014935; OLS slope t: 1.80822 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2; at least 100 grid cases)
- Supporting check: regime-day book Sharpe before costs minus holding Sharpe on same coin-days: -0.126198, passed: False
- Counts: grid cases: 861
- Decided by: The slope t lies between -2 and 2.
- Reading: Cases are all falling-regime bars (regime_trend) at positions 0, 10, 20, ... of each window with a 10-bar forward return in the window, forecast 0 included; the slope t is the pooled OLS slope over its standard error with an intercept; the coin mean is over the non-overlapping 10-bar grid of all its windows; the book's daily return before costs is the held allocation times the next close-to-close return on falling days, averaged over coins per day; the plan's minimum of 100 grid cases maps to 'not observable'.
- Size: unusual move +0.33 % (t 0.48, the cases of one day together: 489 days) per case over 10 bars, 0.013 of the coin's usual move (14.50 %); normal drift in its direction +0.09 %, total +0.42 %; 862 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.808 (not below 1), 861 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g2.b1_young-decline-bounce-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2.b1_young-decline-bounce-more-coins_1d`
Measure: `measure.py`
