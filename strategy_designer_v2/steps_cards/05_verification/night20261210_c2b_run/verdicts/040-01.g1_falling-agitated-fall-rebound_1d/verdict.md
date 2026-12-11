---
plan: 040-01.g1_falling-agitated-fall-rebound_1d
idea: 040-01.g1_falling-agitated-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1396 of 1396; 90 % needed).
Evidence:
- Main measure: mean daily sum across coins of long position x (next-day return - coin mean daily return): 0.00215863; t of the mean of day sums: 0.736333 (threshold: confirm t >= 2 over >= 30 days with slope > 0; reject t <= -2 over >= 30 days)
- Supporting check: slope of next-day excess return on forecast, long bars: -1.01411e-05, passed: False
- Counts: distinct days with a position: 604, bars with a long position: 1323
- Decided by: The main t is between -2 and 2 (or cannot be computed) over at least 30 days. No effect (common/verdicts.md): t in the idea's direction +0.736 (below 1), 604 cases (30 needed).
- Reading: Bars with a long position are those where postRebalance_current_allocation > 0, with no extra regime filter. Days are UTC calendar days of the bar's timestamp. The slope is an OLS of the per-bar excess return on that bar's forecast.
- Size: unusual move +0.22 % (t 0.78, the cases of one day together: 464 days) per case over 1 bars, 0.038 of the coin's usual move (5.08 %); normal drift in its direction +0.08 %, total +0.29 %; 931 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.736 (below 1), 604 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/040-01.g1_falling-agitated-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/040-01.g1_falling-agitated-fall-rebound_1d`
Measure: `measure.py`
