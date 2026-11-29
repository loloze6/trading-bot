---
plan: 058-01.g2.g1.d1_bounce-in-decline-wick-fade_1d
idea: 058-01.g2.g1.d1_bounce-in-decline-wick-fade
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-direction next-day excess return over cases (forecast < 0): 0.00432371; t of the mean, cases of one day taken together: 1.53095 (threshold: confirm: >= 100 cases, mean > 0 with t >= 2 and slope > 0; reject: >= 100 cases, mean < 0 with t <= -2)
- Supporting check: slope of short excess next-day return on |forecast| (post_pipeline_value): 0.000824219, passed: True
- Counts: cases: 1185, days with cases: 421, cases in slope: 1185
- Decided by: Inconclusive rule: t between -2 and 2 (or not computable) with at least 100 cases.
- Reading: The situation is checked as the regime rule rebuilt from closes inside each window (1-day return > 0 and 3-day return < 0, short side), on active bars whose 3 prior closes are in the window, without recomputing the falling-agitated profile whose 365-day volatility percentile needs history the record does not hold; the coin's mean daily return is the mean of all its 1-day returns pooled over its windows; the day-clustered t sums the cases' deviations per UTC day, with a D/(D-1) correction; the slope uses cases with a recorded post_pipeline_value.
- Size: unusual move +0.47 % (t 1.45, the cases of one day together: 325 days) per case over 1 bars, 0.096 of the coin's usual move (4.79 %); normal drift in its direction -0.09 %, total +0.38 %; 825 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.531 (not below 1), 421 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.d1_bounce-in-decline-wick-fade_1d.md`
Record: `steps_cards/04_backtest/night8_fallingagitated_run/common/backtests/058-01.g2.g1.d1_bounce-in-decline-wick-fade_1d`
Measure: `measure.py`
