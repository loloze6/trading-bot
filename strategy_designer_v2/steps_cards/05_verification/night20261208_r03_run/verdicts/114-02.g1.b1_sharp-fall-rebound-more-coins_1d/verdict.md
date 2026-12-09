---
plan: 114-02.g1.b1_sharp-fall-rebound-more-coins_1d
idea: 114-02.g1.b1_sharp-fall-rebound-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1948 of 1948; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (in-regime bars): 0.000367109; slope t, day-clustered: 1.28355 (threshold: t >= 2 confirms (with supporting check passing); t <= -2 rejects; otherwise inconclusive)
- Supporting check: forecast-weighted mean next-day excess return, forecast > 0: 0.00339162, passed: True
- Counts: in-regime bars with forecast > 0: 1929, distinct days of in-regime bars with forecast > 0: 911, in-regime bars in the regression: 3849, distinct days in the regression (clusters): 1498
- Decided by: Inconclusive: the slope's t is between -2 and 2.
- Reading: In-regime means regime_trend == 'rising' and regime_agitation == 'agitated'. The excess return is close[t+1]/close[t]-1 minus the coin's mean 1-bar return over all its windows. The slope's t uses day-clustered (CR1) standard errors from OLS with an intercept. The minimum is read as both counts being required (at least 150 bars with forecast > 0, and at least 100 distinct days), counted on bars that have a next-day return. In the situation check, the raw value's sign (or the day's return where it is not recorded) marks the fall.
- Size: unusual move +0.25 % (t 0.83, the cases of one day together: 639 days) per case over 1 bars, 0.050 of the coin's usual move (5.19 %); normal drift in its direction +0.10 %, total +0.35 %; 1279 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.284 (not below 1), 911 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r03_run/plans/114-02.g1.b1_sharp-fall-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r03_run/backtests/114-02.g1.b1_sharp-fall-rebound-more-coins_1d`
Measure: `measure.py`
