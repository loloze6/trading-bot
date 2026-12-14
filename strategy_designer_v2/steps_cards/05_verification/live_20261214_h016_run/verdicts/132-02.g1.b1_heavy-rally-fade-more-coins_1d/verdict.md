---
plan: 132-02.g1.b1_heavy-rally-fade-more-coins_1d
idea: 132-02.g1.b1_heavy-rally-fade-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean next-day short-signed excess fade (return minus coin mean, fall positive) on forecast<0 bars: 0.0191308; t of the mean, cases of one day summed: 1.81609 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and heavy-minus-light > 0); reject: mean < 0 with t <= -2)
- Supporting check: heavy-half minus light-half excess fade, split at median volume ratio: 0.0216242, passed: True
- Counts: cases on distinct days: 50, cases: 56, heavy-half cases: 28, light-half cases: 28
- Decided by: The t is between -2 and 2 (or not computable), which the plan calls inconclusive.
- Reading: Cases are all bars with forecast < 0 (the record's forecast already carries the code's regime), the coin mean is over all its windows' 1-day returns, the median split puts ratios above the median in the heavy half and the rest in the light half using the recorded volume ratio (recomputed from volumes if missing), and the situation is a 1-day return >= 2 std of 20 daily returns ending at the bar or the bar before.
- Size: unusual move +1.91 % (t 1.83, the cases of one day together: 50 days) per case over 1 bars, 0.372 of the coin's usual move (5.20 %); normal drift in its direction -0.16 %, total +1.75 %; 56 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.816 (not below 1), 28 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-02.g1.b1_heavy-rally-fade-more-coins_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02.g1.b1_heavy-rally-fade-more-coins_1d`
Measure: `measure.py`
