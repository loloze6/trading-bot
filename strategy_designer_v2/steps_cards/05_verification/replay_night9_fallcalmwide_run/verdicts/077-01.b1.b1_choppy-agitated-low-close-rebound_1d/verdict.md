---
plan: 077-01.b1.b1_choppy-agitated-low-close-rebound_1d
idea: 077-01.b1.b1_choppy-agitated-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (455 of 455; 90 % needed).
Evidence:
- Main measure: mean excess next-day return (coin's next-day return minus its mean daily return) on bars with forecast > 0: 0.0108559; t of the mean, cases of one day combined: 3.10791 (threshold: confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2)
- Supporting check: Welch difference of excess return, forecast above median minus below median (Welch t -0.195): -0.00117144, passed: False
- Counts: cases: 448, distinct days: 291, cases above median: 224, cases below median: 224
- Decided by: t >= 2 but the supporting difference is at or below 0 (or not computable): inconclusive rule.
- Reading: Situation recomputed from prices with range = high - low, the 20-day mean range including the current bar, close location = (high - close)/(high - low), active bars whose 20-bar mean cannot be computed inside the window left out of the agreement; cases are all bars with forecast > 0 and a next close in the same window (no extra regime filter), the coin's mean is over all its windows' 1-bar returns, the t sums deviations per UTC day (cluster standard error with G/(G-1)), and the median split drops cases equal to the median.
- Size: unusual move +1.13 % (t 2.86, the cases of one day together: 244 days) per case over 1 bars, 0.227 of the coin's usual move (5.13 %); normal drift in its direction +0.14 %, total +1.27 %; 366 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.108 (not below 1), 224 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-01.b1.b1_choppy-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/backtests/077-01.b1.b1_choppy-agitated-low-close-rebound_1d`
Measure: `measure.py`
