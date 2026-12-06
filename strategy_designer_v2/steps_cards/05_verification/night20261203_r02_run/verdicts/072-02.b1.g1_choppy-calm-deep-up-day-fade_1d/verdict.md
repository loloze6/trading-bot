---
plan: 072-02.b1.g1_choppy-calm-deep-up-day-fade_1d
idea: 072-02.b1.g1_choppy-calm-deep-up-day-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1307 of 1307; 90 % needed).
Evidence:
- Main measure: short-side mean excess next-day return (cases: forecast <= -2): 0.000432085; t of the mean, cases clustered by day: 0.24378 (threshold: t >= 2 confirms (with deeper half falling more); t <= -2 rejects)
- Supporting check: deeper-half minus shallower-half mean excess next-day return (must be < 0): -0.00187155, passed: True
- Counts: distinct case-days: 674, cases: 1090
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.244 (below 1), 674 cases (30 needed).
- Reading: Up day = close[t] > close[t-1] inside the window (a window's first bar has no prior close and is left out of the situation check); 'below the 20-day high' = recorded raw depth < 0; the coin's mean daily return is the mean of all its in-window 1-bar returns over all windows; the t clusters cases by UTC calendar day (deviations summed per day); the median split puts |forecast| > median in the deeper half and <= median in the shallower half, comparing raw (unsigned) mean excess next-day returns.
- Size: unusual move -0.20 % (t -0.90, the cases of one day together: 450 days) per case over 1 bars, -0.034 of the coin's usual move (4.63 %); normal drift in its direction -0.07 %, total -0.27 %; 653 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.244 (below 1), 674 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/072-02.b1.g1_choppy-calm-deep-up-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/072-02.b1.g1_choppy-calm-deep-up-day-fade_1d`
Measure: `measure.py`
