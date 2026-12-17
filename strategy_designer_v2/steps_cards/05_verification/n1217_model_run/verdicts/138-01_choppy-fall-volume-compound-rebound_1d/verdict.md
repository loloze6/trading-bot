---
plan: 138-01_choppy-fall-volume-compound-rebound_1d
idea: 138-01_choppy-fall-volume-compound-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: slope of excess next-2-bar return on forecast (forecast>0, choppy, 2-bar grid): 0.00109355; OLS slope t, same-day cases summed (day-clustered): 3.21732 (threshold: confirm: slope t >= 2 (with product t >= 2); reject: slope t <= -2; t with same-day cases summed; >= 100 cases)
- Supporting check: product coefficient t in regression on fall, volume ratio and product: -2.50518, passed: False
- Counts: cases: 1686, days: 843, supporting regression cases: 1452
- Decided by: Reject rule: main-measure slope t <= -2 or product-coefficient t <= -2, with at least 100 cases. No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: Cases are grid bars (positions 0, 2, 4, ... per window) with forecast > 0 and regime_trend 'choppy', excess = 2-bar return minus the coin's mean grid 2-bar return over all its windows, both t's use day-clustered (CR1) errors, the fall is -return / std of the 20 daily returns ending on the bar and the volume ratio is volume / its 20-bar mean ending on the bar (recomputed inside each window, rows without 20 bars left out), and the 100-case minimum is applied to the main sample's cases.
- Size: unusual move +0.48 % (t 1.86, the cases of one day together: 944 days) per case over 2 bars, 0.068 of the coin's usual move (7.40 %); normal drift in its direction +0.33 %, total +0.80 %; 1703 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/138-01_choppy-fall-volume-compound-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/138-01_choppy-fall-volume-compound-rebound_1d`
Measure: `measure.py`
