---
plan: 031-03.g1.b1.d2.e2.g1.g2_fade-during-volatility-bursts_1d
idea: 031-03.g1.b1.d2.e2.g1.g2_fade-during-volatility-bursts
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of demeaned next-bar return on forecast: 7.5624e-05; OLS slope t: 3.28707 (threshold: confirm: slope > 0 with t >= 2 and timing gain > 0; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: book timing gain (mean daily return minus position x coin mean daily return): -0.000676226, passed: False
- Counts: bars with a non-zero forecast: 55085, bars in regression: 55178
- Decided by: The slope is positive with t >= 2 but the timing gain is not positive.
- Reading: The 1000-bar minimum is counted on the regression bars (those with a next-bar return in the same window) with a non-zero forecast, and the coin's mean daily return is the mean of all close-to-close daily returns pooled over windows.
- Size: unusual move +0.08 % (t 1.00, the cases of one day together: 3716 days) per case over 1 bars, 0.015 of the coin's usual move (5.44 %); normal drift in its direction +0.00 %, total +0.08 %; 31781 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.287 (not below 1), 55085 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_longreversal_run/plans/031-03.g1.b1.d2.e2.g1.g2_fade-during-volatility-bursts_1d.md`
Record: `steps_cards/04_backtest/night6_longreversal_run/common/backtests/031-03.g1.b1.d2.e2.g1.g2_fade-during-volatility-bursts_1d`
Measure: `measure.py`
