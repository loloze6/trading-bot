---
plan: 070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d
idea: 070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins
fit: exact
status: no effect
---
Situation check: 98 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (459 of 459; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 1-day move: 0.0024281; day-clustered t of the mean: 0.686356 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases on >= 30 distinct days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: slope of unusual move on abs(forecast): 0.00554526, passed: True
- Counts: cases: 459, distinct days: 222
- Decided by: Inconclusive rule: the t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.686 (below 1), 459 cases (30 needed).
- Reading: Every bar with forecast below 0 is a case (the plan calls each a new short bet; horizon 1 bar so all are on the grid); the coin's drift is its mean close-to-close daily return over all its windows; the t is the day-clustered t (deviations summed per day, SE = sqrt(G/(G-1) * sum of squared day sums) / n); the slope is OLS of the unusual move on abs(forecast); the situation is an up close after two or more down closes in the same window, read from the raw component where fewer than 3 prior bars exist.
- Size: unusual move +0.24 % (t 0.69, the cases of one day together: 222 days) per case over 1 bars, 0.065 of the coin's usual move (4.82 %); normal drift in its direction -0.05 %, total +0.19 %; 459 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.686 (below 1), 459 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmfade_run/plans/070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmfade_run/common/backtests/070-01.g1.d1.b1_deep-slide-run-break-fade-more-coins_1d`
Measure: `measure.py`
