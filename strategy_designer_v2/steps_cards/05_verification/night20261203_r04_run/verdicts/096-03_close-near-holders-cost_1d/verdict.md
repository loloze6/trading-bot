---
plan: 096-03_close-near-holders-cost_1d
idea: 096-03_close-near-holders-cost
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (5875 of 5875; 90 % needed).
Evidence:
- Main measure: slope of short-signed 5-bar excess return on |forecast|: -0.000604148; slope t, day-clustered standard error: -0.721454 (threshold: confirm: slope t >= 2 and weighted mean > 0; reject: slope t <= -2; else inconclusive)
- Supporting check: |forecast|-weighted mean short-signed excess return > 0: -0.00296352, passed: False
- Counts: cases: 1143, distinct days: 343
- Decided by: The slope on |forecast| has t between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.721 (below 1), 1143 cases (30 needed).
- Reading: Situation bars are those where the raw vwap_near value is above 0 (close below the VWAP), bars without a recorded raw value count as not in the situation; cases are grid bars (positions 0,5,10,... of each window) with forecast < 0 and a 5-bar return inside the window; the coin's drift is the mean 5-bar return on that grid over all its windows; the slope is OLS with intercept and its standard error sums the (x - mean x) * residual terms per calendar day; fewer than 30 cases or 30 distinct days gives 'not observable'.
- Size: unusual move +0.07 % (t 0.09, the cases of one day together: 326 days) per case over 5 bars, 0.012 of the coin's usual move (11.22 %); normal drift in its direction -0.41 %, total -0.34 %; 482 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.721 (below 1), 1143 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/096-03_close-near-holders-cost_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/096-03_close-near-holders-cost_1d`
Measure: `measure.py`
