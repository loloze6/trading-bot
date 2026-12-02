---
plan: 077-01.b1.b1_choppy-agitated-low-close-rebound_1d
idea: 077-01.b1.b1_choppy-agitated-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (469 of 469; 90 % needed).
Evidence:
- Main measure: mean excess next-day return (coin's next-day return minus its mean daily return) on bars with forecast > 0: 0.00898689; t of the mean, cases of one day combined: 2.18128 (threshold: confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2)
- Supporting check: Welch difference of excess return, forecast above median minus below median (Welch t -0.230): -0.0014389, passed: False
- Counts: cases: 463, distinct days: 317, cases above median: 231, cases below median: 231
- Decided by: t >= 2 but the supporting difference is at or below 0 (or not computable): inconclusive rule.
- Reading: Situation recomputed from prices with range = high - low, the 20-day mean range including the current bar, close location = (high - close)/(high - low), active bars whose 20-bar mean cannot be computed inside the window left out of the agreement; cases are all bars with forecast > 0 and a next close in the same window (no extra regime filter), the coin's mean is over all its windows' 1-bar returns, the t sums deviations per UTC day (cluster standard error with G/(G-1)), and the median split drops cases equal to the median.
- Size: unusual move +0.95 % (t 1.99, the cases of one day together: 257 days) per case over 1 bars, 0.193 of the coin's usual move (4.82 %); normal drift in its direction +0.15 %, total +1.10 %; 370 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.181 (not below 1), 231 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-01.b1.b1_choppy-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-01.b1.b1_choppy-agitated-low-close-rebound_1d`
Measure: `measure.py`
