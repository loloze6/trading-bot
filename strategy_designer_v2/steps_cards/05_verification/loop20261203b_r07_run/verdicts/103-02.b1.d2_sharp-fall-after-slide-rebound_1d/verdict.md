---
plan: 103-02.b1.d2_sharp-fall-after-slide-rebound_1d
idea: 103-02.b1.d2_sharp-fall-after-slide-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (499 of 499; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess next-day return (cases forecast > 0): 0.00544409; t, cases of a day summed: 1.08572 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean excess return (Welch t > 0): 0.573, passed: True
- Counts: distinct case days: 353, cases: 499
- Decided by: The t of the forecast-weighted mean lies between -2 and 2.
- Reading: The situation is checked from closes inside each window (a down day close[t] < close[t-1] and close[t-1] < close[t-11]), active bars whose 11 prior bars are not in the window are left out of the agreement share; the coin's mean daily return is the mean of all its in-window next-day returns over all windows; the t of the forecast-weighted mean is a ratio estimator with each UTC day's weighted deviations summed into one term; the thirds are the pooled cases sorted by forecast, n//3 at each end; the plan's 'fewer than 30 case days' is reported as not observable, as the workflow requires.
- Size: unusual move +0.44 % (t 0.96, the cases of one day together: 254 days) per case over 1 bars, 0.103 of the coin's usual move (4.73 %); normal drift in its direction +0.17 %, total +0.60 %; 349 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.086 (not below 1), 353 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/103-02.b1.d2_sharp-fall-after-slide-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/103-02.b1.d2_sharp-fall-after-slide-rebound_1d`
Measure: `measure.py`
