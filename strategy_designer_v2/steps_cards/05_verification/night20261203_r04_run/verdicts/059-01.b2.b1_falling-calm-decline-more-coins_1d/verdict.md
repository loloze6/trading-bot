---
plan: 059-01.b2.b1_falling-calm-decline-more-coins_1d
idea: 059-01.b2.b1_falling-calm-decline-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3512 of 3512; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-day excess forward return on forecast (forecast < 0, non-overlapping 5-bar grid): -0.000689521; OLS slope t: -1.16669 (threshold: confirm: slope t >= 2 and mean short-direction unusual move > 0; reject: slope t <= -2; else inconclusive; at least 50 cases)
- Supporting check: mean unusual move in the short direction (minus excess 5-day return): 0.00123188, passed: True
- Counts: non-overlapping grid cases with forecast < 0: 697, active bars: 3512
- Decided by: Slope t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -1.167 (below 1), 697 cases (30 needed).
- Reading: Cases pooled over all coins and windows in the record (not the header's coin list), grid at rows 0,5,10,... of each window with forecast < 0 and a 5-bar forward close in the same window; normal drift = each coin's mean 5-bar return on its full non-overlapping grid over all its windows; slope t = OLS slope / its standard error.
- Size: unusual move +0.47 % (t 0.69, the cases of one day together: 368 days) per case over 5 bars, 0.041 of the coin's usual move (11.22 %); normal drift in its direction -0.36 %, total +0.10 %; 681 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.167 (below 1), 697 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/059-01.b2.b1_falling-calm-decline-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/059-01.b2.b1_falling-calm-decline-more-coins_1d`
Measure: `measure.py`
