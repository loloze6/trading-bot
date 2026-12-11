---
plan: 122-02_concentrated-fall-share-rebound_1d
idea: 122-02_concentrated-fall-share-rebound
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1359 of 1359; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar excess return on forecast (regime grid cases): 0.00246932; OLS slope t: 4.62827 (threshold: slope > 0 with t >= 2 confirms (with supporting check); slope < 0 with t <= -2 rejects)
- Supporting check: regime-day book Sharpe minus holding Sharpe, before costs: 0.499311, passed: True
- Counts: grid cases with a forecast above 0: 251, regime grid cases: 538
- Decided by: The slope is positive with t >= 2 and the supporting check passes.
- Reading: The regression pools all regime grid cases of all coins (forecast 0 included), the excess is over the coin's mean 5-bar return on the non-overlapping grid of all its windows, regime bars are regime_trend == 'falling' and regime_agitation == 'agitated', the supporting check's book is the position held x the coin's next-close return (before costs) on regime coin-days, and the plan's 100-case minimum is applied as 'not observable'.
- Size: unusual move +0.30 % (t 0.46, the cases of one day together: 249 days) per case over 5 bars, 0.030 of the coin's usual move (11.59 %); normal drift in its direction +0.41 %, total +0.71 %; 402 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002699 on the check half (2022 onward) against +0.002469 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-02_concentrated-fall-share-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-02_concentrated-fall-share-rebound_1d`
Measure: `measure.py`
