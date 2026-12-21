---
plan: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d
idea: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess 5-bar return of cases (forecast > 0): 0.0163244; t of the weighted mean, cases of one day as one observation: 1.8232 (threshold: confirm: > 0 with day-clustered t >= 2 and top-minus-bottom third > 0; reject: < 0 with t <= -2)
- Supporting check: mean excess 5-bar return, top third minus bottom third by forecast: 0.0245241, passed: True
- Counts: cases: 1516, distinct days: 455
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The 20-day return is computed from closes inside each window (the regime detector's 'trending' slot is used on the first 20 bars where it cannot be), the rise is the sign of the recorded raw component (the day's close-to-close return where not recorded); cases are grid bars (positions 0,5,10,... of each window) with forecast > 0 and a 5-bar forward return inside the window; the coin's mean 5-bar return is the mean over the same grid of all its windows; the t clusters cases by UTC date (per-day sums of forecast-weighted deviations, with a D/(D-1) correction); thirds are split by sorted forecast into three near-equal groups with unweighted means; the plan's minimum counts (100 cases, 60 days) give 'not observable' when unmet.
- Size: unusual move +0.51 % (t 1.29, the cases of one day together: 1331 days) per case over 5 bars, 0.036 of the coin's usual move (12.14 %); normal drift in its direction +0.82 %, total +1.33 %; 3058 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.823 (not below 1), 1516 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1_outsized-rise-uptrend-more-coins_1d`
Measure: `measure.py`
