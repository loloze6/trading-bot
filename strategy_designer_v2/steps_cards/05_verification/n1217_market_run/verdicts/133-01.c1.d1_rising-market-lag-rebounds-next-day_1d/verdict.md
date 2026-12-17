---
plan: 133-01.c1.d1_rising-market-lag-rebounds-next-day_1d
idea: 133-01.c1.d1_rising-market-lag-rebounds-next-day
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (4541 of 4541; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-bar excess return (vs coin's mean daily return), forecast > 0: 0.00257829; t of weighted mean, same-day cases summed: 1.51376 (threshold: confirm: weighted mean > 0 with t >= 2 (and Spearman > 0); reject: weighted mean < 0 with t <= -2)
- Supporting check: Spearman(forecast, next-bar excess return) > 0: 0.0374574, passed: True
- Counts: bars with forecast > 0: 4494, distinct days: 1962
- Decided by: Inconclusive rule: t between -2 and 2.
- Reading: Cases are all bars with forecast > 0 that have a next bar in the same window (no regime filter beyond the forecast itself); the coin's mean is its mean 1-bar return over all its windows; the t of the forecast-weighted mean uses a day-clustered standard error sqrt(D/(D-1) * sum_days(sum_i f_i*(x_i - m))^2) / sum f; the plan's 'fewer is inconclusive' for minimum counts is reported as 'not observable' per the workflow.
- Size: unusual move +0.09 % (t 0.58, the cases of one day together: 1500 days) per case over 1 bars, 0.023 of the coin's usual move (5.40 %); normal drift in its direction +0.14 %, total +0.24 %; 2656 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.514 (not below 1), 1962 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-01.c1.d1_rising-market-lag-rebounds-next-day_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-01.c1.d1_rising-market-lag-rebounds-next-day_1d`
Measure: `measure.py`
