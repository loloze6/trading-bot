---
plan: 042-01.d2_down-day-low-close-rebound_1d
idea: 042-01.d2_down-day-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast (pooled, forecast > 0 regime bars): 0.000257644; OLS slope t: 1.30035 (threshold: slope t >= 2 with forecast-weighted mean excess > 0 to confirm; t <= -2 to reject; at least 100 down-day regime bars)
- Supporting check: forecast-weighted mean next-day excess return: 0.00217748, passed: True
- Counts: down-day regime bars: 1187
- Decided by: The slope's t is between -2 and 2.
- Reading: Down-day regime bars are the pooled cases used in the regression: bars with regime_trend 'falling' and regime_agitation 'agitated', forecast above 0 and a next close inside the same window; the slope t is the ordinary OLS t (slope / its standard error) and the situation check takes the recorded raw component (>0, down day) where present, recomputing down day and close-below-high from prices elsewhere.
- Size: unusual move +0.08 % (t 0.31, the cases of one day together: 378 days) per case over 1 bars, 0.013 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.18 %; 705 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.300 (not below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/042-01.d2_down-day-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/042-01.d2_down-day-low-close-rebound_1d`
Measure: `measure.py`
