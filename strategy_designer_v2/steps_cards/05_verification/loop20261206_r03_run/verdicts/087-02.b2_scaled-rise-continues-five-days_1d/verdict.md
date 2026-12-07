---
plan: 087-02.b2_scaled-rise-continues-five-days_1d
idea: 087-02.b2_scaled-rise-continues-five-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 5-day return: 0.0121435; t of the weighted mean, same-day cases taken together: 0.972741 (threshold: confirm: > 0 with t >= 2 (and check passes); reject: < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean excess return: 0.0125115, passed: True
- Counts: cases: 444, distinct days: 210
- Decided by: The t of the forecast-weighted mean excess return lies between -2 and 2: the inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.973 (below 1), 444 cases (30 needed).
- Reading: Cases are the grid bars (positions 0,5,10,... of each window) in a rising and agitated regime with forecast > 0; the coin's mean 5-day return is the mean over that same grid on all its windows; the t is a day-clustered standard error of the forecast-weighted mean (weighted deviations summed per day, G/(G-1) correction); the halves are the lower and upper floor(n/2) cases ranked by forecast, compared by unweighted mean excess return; fewer than 30 cases or 30 days gives 'not observable'.
- Size: unusual move +0.31 % (t 0.40, the cases of one day together: 345 days) per case over 5 bars, 0.041 of the coin's usual move (11.90 %); normal drift in its direction +0.69 %, total +1.00 %; 517 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.973 (below 1), 444 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/087-02.b2_scaled-rise-continues-five-days_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b2_scaled-rise-continues-five-days_1d`
Measure: `measure.py`
