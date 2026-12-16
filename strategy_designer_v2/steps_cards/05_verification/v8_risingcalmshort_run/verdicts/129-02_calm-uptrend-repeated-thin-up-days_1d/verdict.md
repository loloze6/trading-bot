---
plan: 129-02_calm-uptrend-repeated-thin-up-days_1d
idea: 129-02_calm-uptrend-repeated-thin-up-days
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2458 of 2458; 90 % needed).
Evidence:
- Main measure: mean short-side excess 5-bar return weighted by |forecast|: 0.00451025; t, cases of one day summed: 0.779361 (threshold: confirm: > 0 with t >= 2 and supporting check < 0; reject: < 0 with t <= -2)
- Supporting check: mean excess 5-bar return (count >= 2) minus (count == 1): 0.00802383, passed: False
- Counts: cases: 477, distinct days: 248
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.779 (below 1), 477 cases (30 needed).
- Reading: Cases are grid bars at positions 0,5,10,... of each window with forecast < 0 and a close 5 bars later in the window, the coin mean is the mean 5-bar grid return over all its windows, and the t sums the weighted deviations per UTC day (with a k/(k-1) correction). The supporting check uses the unflipped, unweighted excess return, so below 0 means a larger fall. Its count is the recorded last_history_value, or the count rebuilt from prices where it is missing. The plan's 'too few cases' rule is reported as not observable.
- Size: unusual move +0.52 % (t 0.98, the cases of one day together: 302 days) per case over 5 bars, 0.063 of the coin's usual move (11.92 %); normal drift in its direction -0.71 %, total -0.20 %; 426 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.779 (below 1), 477 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/129-02_calm-uptrend-repeated-thin-up-days_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/129-02_calm-uptrend-repeated-thin-up-days_1d`
Measure: `measure.py`
