---
plan: 122-02_concentrated-fall-share-rebound_1d
idea: 122-02_concentrated-fall-share-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2542 of 2542; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return on forecast (regime grid cases): 0.00259047; OLS slope t: 5.95273 (threshold: slope > 0 with t >= 2 confirms (with supporting check); slope < 0 with t <= -2 rejects)
- Supporting check: regime-day book Sharpe minus holding Sharpe, before costs: 0.294924, passed: True
- Counts: grid cases with a forecast above 0: 485, regime grid cases: 1016
- Decided by: The slope is positive with t >= 2 and the supporting check passes.
- Reading: The regression pools all regime grid cases of all coins (forecast 0 included), the excess is over the coin's mean 5-bar return on the non-overlapping grid of all its windows, regime bars are regime_trend == 'falling' and regime_agitation == 'agitated', the supporting check's book is the position held x the coin's next-close return (before costs) on regime coin-days, and the plan's 100-case minimum is applied as 'not observable'.
- Size: unusual move +0.68 % (t 1.04, the cases of one day together: 346 days) per case over 5 bars, 0.059 of the coin's usual move (11.90 %); normal drift in its direction +0.56 %, total +1.24 %; 759 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-02_concentrated-fall-share-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/common/backtests/122-02_concentrated-fall-share-rebound_1d`
Measure: `measure.py`
