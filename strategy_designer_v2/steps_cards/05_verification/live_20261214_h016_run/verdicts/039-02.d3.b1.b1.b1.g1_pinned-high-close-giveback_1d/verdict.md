---
plan: 039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback_1d
idea: 039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: mean next-day excess return of the largest shorts (choppy-agitated bars): -0.00551403; t of the mean, cases of one day summed: -1.02067 (threshold: t <= -2 confirms (with supporting difference < 0); t >= +2 rejects; min 30 cases on 30 distinct days)
- Supporting check: largest shorts' mean excess minus forecast -2..0 bars' mean excess (must be < 0): -0.00843702, passed: True
- Counts: cases: 102, distinct days: 85, comparison bars (forecast -2 to 0): 1208
- Decided by: The t lies between -2 and +2, which the plan calls inconclusive.
- Reading: Situation = raw close location above mid-range (> 0) with a short forecast; cases = choppy-agitated bars with forecast <= the 20th percentile of all such bars' forecasts below -2, pooled over all coins and windows; comparison group = forecasts from -2 to 0 inclusive (low closes give 0); coin mean = mean next-bar return over all its bars in all windows; t = mean / day-clustered standard error (deviations summed per day, G/(G-1) correction); the plan's 'fewer than 30 cases or days' is reported as not observable.
- Size: unusual move +0.57 % (t 2.13, the cases of one day together: 316 days) per case over 1 bars, 0.114 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.42 %; 432 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.021 (not below 1), 102 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/039-02.d3.b1.b1.b1.g1_pinned-high-close-giveback_1d`
Measure: `measure.py`
