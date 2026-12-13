---
plan: 035-01.g1_second-down-day-rebound_1d
idea: 035-01.g1_second-down-day-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (657 of 657; 90 % needed).
Evidence:
- Main measure: t of slope of next-day excess return on forecast (forecast > 0 bars, clustered by day): -0.21383; day-clustered OLS slope t: -0.21383 (threshold: slope t >= 2 with positive mean excess confirms; slope t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean next-day excess return over coin mean on forecast > 0 bars: 0.000893754, passed: True
- Counts: forecast > 0 bars: 647, distinct days: 340
- Decided by: Inconclusive: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.214 (below 1), 340 cases (30 needed).
- Reading: The down-close streak (a regime-detector component, not recorded) is recomputed from closes as strictly lower closes on bar t and t-1 inside each window, with each window's first two bars left out of the agreement; the regression uses every forecast > 0 bar with a next close in its window, without filtering on the regime columns, with day-clustered errors (CR1 small-sample correction), and the minimum counts are taken on those bars.
- Size: unusual move +0.00 % (t 0.01, the cases of one day together: 247 days) per case over 1 bars, 0.004 of the coin's usual move (5.08 %); normal drift in its direction +0.07 %, total +0.08 %; 420 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.214 (below 1), 340 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/035-01.g1_second-down-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/035-01.g1_second-down-day-rebound_1d`
Measure: `measure.py`
