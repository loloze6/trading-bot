---
plan: 134-01.b2_market-fall-rebound-wider-coins_1d
idea: 134-01.b2_market-fall-rebound-wider-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean next-day excess return, forecast > 0, pooled over coins: 0.00267907; t of weighted mean, days as cases: 1.50935 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and top-minus-bottom third > 0); reject: mean < 0 with t <= -2)
- Supporting check: mean next-day excess, top third of forecasts minus bottom third (t by day): 0.0038842, passed: True
- Counts: distinct market-fall days with a positive forecast: 1807, bars with forecast > 0 measured: 13793
- Decided by: The day-clustered t lies between -2 and 2.
- Reading: Situation = raw market_fall log move < 0 with forecast > 0; the main t sums each day's forecast-weighted deviations into one case (cluster-by-day t of the weighted mean); thirds are pooled forecast terciles (top: forecast >= 2/3 quantile, bottom: <= 1/3 quantile), unweighted means, with t a Welch t on per-day means of each third; the 100-day minimum counts distinct UTC days holding a measured bar with forecast > 0, and a shortfall is reported as not observable.
- Size: unusual move +0.08 % (t 0.49, the cases of one day together: 1205 days) per case over 1 bars, 0.011 of the coin's usual move (5.50 %); normal drift in its direction +0.13 %, total +0.21 %; 9185 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.509 (not below 1), 1807 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/134-01.b2_market-fall-rebound-wider-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/134-01.b2_market-fall-rebound-wider-coins_1d`
Measure: `measure.py`
