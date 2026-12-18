---
plan: 133-03_laggard-keeps-lagging-rising-leaders_1d
idea: 133-03_laggard-keeps-lagging-rising-leaders
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean lag: coin 5-day return minus market mean, minus coin's mean relative return: 0.00073528; t clustered by day: 0.259307 (threshold: confirm: mean < 0 with t <= -2 over >= 30 cases; reject: mean > 0 with t >= +2 over >= 30 cases)
- Supporting check: OLS slope of lag on raw gap (behind) below 0: 0.0121891, passed: False
- Counts: cases: 1251, distinct days: 379
- Decided by: The day-clustered t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.259 (below 1), 1251 cases (30 needed).
- Reading: situation = raw gap >= k*0.10 and coin 5-day log move >= -k*0.10 for some k in 1..3, side short; active bars in a window's first 5 rows (coin move unreadable) are left out of the check; the market mean averages the coin's and every other coin's 5-day simple return available at both ends, the coin's mean relative return is taken over its grid bars of all windows, and the clustered t is the mean over sqrt(sum of per-day summed deviations squared)/n.
- Size: unusual move +0.12 % (t 0.25, the cases of one day together: 1149 days) per case over 5 bars, 0.009 of the coin's usual move (12.26 %); normal drift in its direction -1.03 %, total -0.91 %; 2172 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.259 (below 1), 1251 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_leaders_run/plans/133-03_laggard-keeps-lagging-rising-leaders_1d.md`
Record: `steps_cards/04_backtest/n1218_leaders_run/backtests/133-03_laggard-keeps-lagging-rising-leaders_1d`
Measure: `measure.py`
