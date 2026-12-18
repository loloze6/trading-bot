---
plan: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d
idea: 133-01.c1.c1.g1.b1_broad-move-carries-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (10308 of 10308; 90 % needed).
Evidence:
- Main measure: mean forecast-weighted unusual 3-day return: 0.0066709; day-clustered t: 1.64128 (threshold: confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with day-clustered t <= -2; else inconclusive; at least 100 distinct grid days with cases in the rising regime)
- Supporting check: none
- Counts: distinct grid days holding cases in the rising regime: 983, cases: 3365
- Decided by: The day-clustered t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation = market_move raw value nonzero with forecast sign equal to its sign (regime left to the regime columns); cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'rising', nonzero forecast and a 3-bar forward close inside the window; the coin's mean 3-bar return is over all grid bars of all its windows; days are UTC calendar dates of the case bars; day-clustered t = mean / (sqrt(G/(G-1) * sum over days of summed deviations squared) / n).
- Size: unusual move +0.10 % (t 0.29, the cases of one day together: 929 days) per case over 3 bars, 0.016 of the coin's usual move (9.04 %); normal drift in its direction +0.03 %, total +0.13 %; 3080 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.641 (not below 1), 983 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.g1.b1_broad-move-carries-more-coins_1d`
Measure: `measure.py`
