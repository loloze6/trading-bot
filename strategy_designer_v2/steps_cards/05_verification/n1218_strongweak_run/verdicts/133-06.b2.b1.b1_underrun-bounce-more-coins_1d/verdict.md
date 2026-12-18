---
plan: 133-06.b2.b1.b1_underrun-bounce-more-coins_1d
idea: 133-06.b2.b1.b1_underrun-bounce-more-coins
fit: exact
status: inconclusive
---
Situation check: 96 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day return minus the coin's mean daily return, on bars with forecast > 0: 0.00244305; day-clustered t: 1.67776 (threshold: confirm: mean > 0 with day-clustered t >= 2 and Spearman > 0; reject: mean < 0 with day-clustered t <= -2)
- Supporting check: Spearman(forecast, next-day excess return) > 0: 0.0644236, passed: True
- Counts: distinct days with a case: 1707, cases: 7109
- Decided by: The day-clustered t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation read as gap component < 0 (coin under the group) and mean one-day log move of the other coins in the record < 0 (others fell), long side; next-day return uses the next row of the same window, the coin's mean daily return is over all its in-window one-day returns, the day-clustered t sums each calendar day's deviations into one observation, and the 100-day minimum gives 'not observable' when unmet.
- Size: unusual move +0.26 % (t 1.61, the cases of one day together: 1578 days) per case over 1 bars, 0.046 of the coin's usual move (5.56 %); normal drift in its direction +0.12 %, total +0.38 %; 5774 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.678 (not below 1), 1707 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b1_underrun-bounce-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b1_underrun-bounce-more-coins_1d`
Measure: `measure.py`
