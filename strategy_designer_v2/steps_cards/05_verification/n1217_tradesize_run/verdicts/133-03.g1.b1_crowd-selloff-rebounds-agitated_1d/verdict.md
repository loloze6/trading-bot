---
plan: 133-03.g1.b1_crowd-selloff-rebounds-agitated_1d
idea: 133-03.g1.b1_crowd-selloff-rebounds-agitated
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (538 of 538; 90 % needed).
Evidence:
- Main measure: mean unusual 2-bar move over long bets on agitated bars (before costs): 0.0142007; t of the mean, cases of one day pooled: 2.33396 (threshold: confirm: mean > 0 with day-pooled t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of unusual move on forecast size: -0.00105944, passed: False
- Counts: distinct case days: 239, cases: 363, active bars: 538
- Decided by: A t of 2 or more whose slope on the forecast size is not positive is inconclusive.
- Reading: A case is the first long bet (forecast rise >= 2 points from its lowest long level since the last bet, from 0 after flat) in each 2-bar grid cell (positions 0,2,4,... of each window) on a bar whose regime_agitation is 'agitated', its return taken from that bar's close over 2 bars within the window; the drift is the coin's mean 2-bar return on the same grid over all its windows; the 'forecast size' of the slope is the forecast at the signal bar; the day-pooled t uses the clustered standard error with a G/(G-1) correction (the ordinary t when each day has one case).
- Size: unusual move +1.42 % (t 2.34, the cases of one day together: 239 days) per case over 2 bars, 0.186 of the coin's usual move (7.30 %); normal drift in its direction +0.13 %, total +1.55 %; 363 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.334 (not below 1), 239 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03.g1.b1_crowd-selloff-rebounds-agitated_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.g1.b1_crowd-selloff-rebounds-agitated_1d`
Measure: `measure.py`
