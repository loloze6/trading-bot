---
plan: 077-02.b2_deep-close-ten-day-rebound_1d
idea: 077-02.b2_deep-close-ten-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2792 of 2792; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar excess return (over coin's mean) on forecast: 0.00265628; t, errors clustered by day: 1.25063 (threshold: confirm: slope > 0 with t >= 2 and top-third check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean excess 10-bar return of top third of cases by forecast: 0.019637, passed: True
- Counts: grid cases in regime: 263, distinct days: 99
- Decided by: Inconclusive rule: the slope's |t| is below 2.
- Reading: Situation = raw depth (last_history_value, recomputed from prices only where not recorded) strictly below 0 with a positive (long) forecast; grid = rows 0,10,20,... of each window with a 10-bar forward close inside the window; the coin's mean 10-bar return is the mean over all its grid returns in all windows; slope from pooled OLS with intercept, t with CR1 errors clustered by UTC day; the top third is the ceil(n/3) cases with the largest forecast (stable sort).
- Size: unusual move +0.87 % (t 0.83, the cases of one day together: 180 days) per case over 10 bars, 0.059 of the coin's usual move (16.36 %); normal drift in its direction +0.65 %, total +1.52 %; 268 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.251 (not below 1), 263 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/077-02.b2_deep-close-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/077-02.b2_deep-close-ten-day-rebound_1d`
Measure: `measure.py`
