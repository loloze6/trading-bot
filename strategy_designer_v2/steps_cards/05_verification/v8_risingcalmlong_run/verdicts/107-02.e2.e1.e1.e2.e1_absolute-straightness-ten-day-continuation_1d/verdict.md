---
plan: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d
idea: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1827 of 1827; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of excess 10-bar return on forecast: 0.0037524; OLS slope t: 1.52524 (threshold: confirm if t >= 2 (with top-third mean excess > 0); reject if t <= -2)
- Supporting check: mean excess 10-bar return of top third of cases by forecast: 0.0334553, passed: True
- Counts: independent cases: 172
- Decided by: The slope's t is between -2 and 2.
- Reading: Cases are grid bars (positions 0, 10, 20, ... of each window) with a non-zero forecast and a close 10 bars later in the same window; the coin's mean 10-bar return is taken on that same grid over all its windows; the slope's t is the ordinary least-squares t (intercept included); the top third is the first ceil(n/3) cases sorted by forecast descending (stable order for ties); the plan's 'fewer than 30 cases' rule is reported as not observable per the workflow; active bars in a window's first 10 rows are left out of the situation agreement.
- Size: unusual move +2.30 % (t 1.54, the cases of one day together: 186 days) per case over 10 bars, 0.133 of the coin's usual move (17.10 %); normal drift in its direction +1.80 %, total +4.10 %; 250 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.525 (not below 1), 172 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation_1d`
Measure: `measure.py`
