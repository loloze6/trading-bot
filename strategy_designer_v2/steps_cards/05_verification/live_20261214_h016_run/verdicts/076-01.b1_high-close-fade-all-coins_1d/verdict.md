---
plan: 076-01.b1_high-close-fade-all-coins_1d
idea: 076-01.b1_high-close-fade-all-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: mean next-day short-direction excess return over the coin's mean daily return (choppy agitated short bets): 0.00439471; t of the mean, cases summed per day: 1.71639 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 100 distinct case days)
- Supporting check: larger-forecast half minus smaller-forecast half mean excess return: 0.0041675, passed: True
- Counts: distinct case days: 427, cases: 601
- Decided by: The main t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation read as raw close location > 0 (recorded last_history_value, recomputed from prices where missing) with a negative forecast; a case is a short bet (short forecast rising >= 2 from its lowest level since the last bet) on a choppy agitated bar with a next close in the same window; the t uses the per-case mean with a day-clustered standard error (deviations from the mean summed per day, D/(D-1) correction); halves are the n//2 smallest and n//2 largest |forecast| cases, the middle case dropped when n is odd.
- Size: unusual move +0.44 % (t 1.72, the cases of one day together: 427 days) per case over 1 bars, 0.085 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.29 %; 601 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.716 (not below 1), 427 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/076-01.b1_high-close-fade-all-coins_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/076-01.b1_high-close-fade-all-coins_1d`
Measure: `measure.py`
