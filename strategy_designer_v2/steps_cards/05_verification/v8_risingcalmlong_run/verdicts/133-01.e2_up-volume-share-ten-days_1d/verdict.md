---
plan: 133-01.e2_up-volume-share-ten-days_1d
idea: 133-01.e2_up-volume-share-ten-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3204 of 3204; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-day excess return on forecast, day-clustered t: 0.0111098; slope t, SE clustered by day: 1.81475 (threshold: slope > 0 with t >= 2 and top-minus-bottom-third > 0 confirms; slope t <= -2 rejects; else inconclusive)
- Supporting check: top-minus-bottom-third mean excess 10-day return (Welch t 1.849): 0.0523798, passed: True
- Counts: independent in-regime grid cases: 301, distinct days: 132
- Decided by: The slope t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Coin drift is the mean of its non-overlapping 10-bar returns on the per-window grids over all its windows; cases are in-regime grid bars (regime_trend 'rising' and regime_agitation 'calm') with a recorded post_pipeline_value; terciles are the bottom and top floor(n/3) cases after a stable sort by forecast; clustered standard errors use the usual G/(G-1)*(N-1)/(N-K) correction.
- Size: unusual move +3.57 % (t 2.10, the cases of one day together: 172 days) per case over 10 bars, 0.205 of the coin's usual move (17.10 %); normal drift in its direction +1.76 %, total +5.33 %; 229 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.815 (not below 1), 301 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-01.e2_up-volume-share-ten-days_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-01.e2_up-volume-share-ten-days_1d`
Measure: `measure.py`
