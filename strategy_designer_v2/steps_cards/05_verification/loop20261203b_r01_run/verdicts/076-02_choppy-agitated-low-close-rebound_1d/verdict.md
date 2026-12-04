---
plan: 076-02_choppy-agitated-low-close-rebound_1d
idea: 076-02_choppy-agitated-low-close-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1022 of 1022; 90 % needed).
Evidence:
- Main measure: mean next-day excess return (vs coin's mean daily return) on choppy-agitated bars with forecast > 0: 0.00346482; t of the mean, cases pooled per day: 1.55464 (threshold: confirm: mean > 0 with day-pooled t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: grading: excess return above-median forecast minus below-median, Welch t: 1.45996, passed: False
- Counts: distinct days with a case: 696, cases: 1013, cases above median forecast: 506, cases below median forecast: 506
- Decided by: The main measure has |t| < 2, which the plan calls inconclusive.
- Reading: Cases are every choppy-agitated bar with forecast > 0 (the plan's words, not only forecast rises); the main t pools cases per UTC day (deviations summed per day, cluster SE with D/(D-1) correction); the grading split uses cases strictly above vs strictly below the median forecast; the plan's 100-day minimum, if unmet, gives 'not observable'; the situation uses the recorded raw value < 0 (close below the range's middle), else the prices.
- Size: unusual move +0.50 % (t 1.84, the cases of one day together: 506 days) per case over 1 bars, 0.100 of the coin's usual move (4.73 %); normal drift in its direction +0.17 %, total +0.67 %; 711 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.555 (not below 1), 506 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/076-02_choppy-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/076-02_choppy-agitated-low-close-rebound_1d`
Measure: `measure.py`
