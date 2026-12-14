---
plan: 067-02.b1.g1_choppy-agitated-fall-carries_1d
idea: 067-02.b1.g1_choppy-agitated-fall-carries
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1041 of 1041; 90 % needed).
Evidence:
- Main measure: mean of (10-bar forward return minus coin's mean 10-bar return) x (-forecast/10) on grid bars with forecast < 0: -0.00658216; t of the mean, cases of one day pooled: -0.343968 (threshold: confirm: positive with t >= 2 and supporting check passed; reject: negative with t <= -2)
- Supporting check: mean excess fall of larger-|forecast| half minus smaller half: -0.0191838, passed: False
- Counts: independent cases (days): 64, cases: 101
- Decided by: The t of the main measure lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.344 (below 1), 64 cases (30 needed).
- Reading: Independent cases are counted as the distinct days the grid cases fall on (cases of one day pooled, as the t pools them), the plan's 'fewer than 30 independent cases' minimum is applied as 'not observable', the day-pooled t uses a G/(G-1) correction, and the |forecast| split puts cases above the median in the larger half and the rest in the smaller half.
- Size: unusual move +1.69 % (t 1.08, the cases of one day together: 109 days) per case over 10 bars, 0.092 of the coin's usual move (16.59 %); normal drift in its direction -1.35 %, total +0.34 %; 138 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.344 (below 1), 64 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/067-02.b1.g1_choppy-agitated-fall-carries_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/067-02.b1.g1_choppy-agitated-fall-carries_1d`
Measure: `measure.py`
