---
plan: 133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d
idea: 133-03.b2.b1_agitated-crowd-sell-off-rebounds
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (538 of 538; 90 % needed).
Evidence:
- Main measure: mean unusual 2-day return after a long bet opens (grid bars), before costs: 0.0163595; t of the mean, cases summed per day: 1.70094 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual return, larger-forecast half minus smaller-forecast half: -0.00512001, passed: False
- Counts: cases: 183, distinct days: 116
- Decided by: Inconclusive rule: t lies between -2 and 2.
- Reading: Situation = a one-day fall (close below previous close in the window, the bar's open on a window's first bar) with the component's raw value non-zero (which the Fidelity says encodes the count burst and size drop), side long; cases are only grid bars (positions 0, 2, ... of each window) on which a long bet opens, without an extra regime filter; t clusters case deviations summed per UTC day; the supporting check compares the top floor(n/2) against the bottom floor(n/2) cases by forecast; the plan's 'fewer than 30 cases on 30 distinct days' is applied as a minimum count (not observable).
- Size: unusual move +1.42 % (t 2.34, the cases of one day together: 239 days) per case over 2 bars, 0.186 of the coin's usual move (7.30 %); normal drift in its direction +0.13 %, total +1.55 %; 363 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.701 (not below 1), 183 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d`
Measure: `measure.py`
