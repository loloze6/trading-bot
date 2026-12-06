---
plan: 094-01.g1_rising-agitated-quiet-bar-fade_4h
idea: 094-01.g1_rising-agitated-quiet-bar-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (11724 of 11724; 90 % needed).
Evidence:
- Main measure: mean unusual 6-bar move, short direction (day-pooled t): 0.00160135; t of the mean, cases of one day pooled: 1.25507 (threshold: confirm: t >= 2 with slope on |forecast| > 0; reject: t <= -2)
- Supporting check: OLS slope of unusual move on |forecast|: -0.000128004, passed: False
- Counts: cases: 2776, distinct days: 1376
- Decided by: The t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are the holding-period bets (|forecast| on the short side rising >= 2 points from its lowest level since the last bet, from 0 after flat), the first in each 6-bar grid cell from each window's first row, with the drift as the mean of the coin's non-overlapping 6-bar grid returns over all its windows and the situation taken as raw compression > 0 with a negative forecast.
- Size: unusual move +0.16 % (t 1.26, the cases of one day together: 1376 days) per case over 6 bars, 0.029 of the coin's usual move (4.86 %); normal drift in its direction -0.20 %, total -0.04 %; 2776 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.255 (not below 1), 2776 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/094-01.g1_rising-agitated-quiet-bar-fade_4h.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/094-01.g1_rising-agitated-quiet-bar-fade_4h`
Measure: `measure.py`
