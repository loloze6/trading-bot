---
plan: 133-01_laggard-catches-broad-rise_1d
idea: 133-01_laggard-catches-broad-rise
fit: exact
status: no effect
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 5-bar excess return over the coin's mean 5-bar return, on grid bars with forecast > 0: -0.00488852; t of the mean, cases summed per day: -0.91152 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean excess of cases with forecast above the cases' median >= mean excess of the remaining cases: 0.00676036, passed: True
- Counts: distinct case days: 330, cases: 1568
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.912 (below 1), 330 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with forecast > 0 and a close 5 bars later in the same window; the coin's mean 5-bar return is taken on the same grid over all its windows; the t uses deviations summed per UTC day; 'above the median' is strictly above, the rest are the remaining cases; the plan's 'fewer than 30 distinct case days' minimum is reported as 'not observable' as the workflow requires.
- Size: unusual move +0.23 % (t 0.65, the cases of one day together: 1192 days) per case over 5 bars, 0.020 of the coin's usual move (12.08 %); normal drift in its direction +0.72 %, total +0.95 %; 3505 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.912 (below 1), 330 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01_laggard-catches-broad-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01_laggard-catches-broad-rise_1d`
Measure: `measure.py`
