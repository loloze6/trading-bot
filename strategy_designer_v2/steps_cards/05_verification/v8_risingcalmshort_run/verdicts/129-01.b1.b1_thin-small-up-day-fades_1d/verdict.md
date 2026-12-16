---
plan: 129-01.b1.b1_thin-small-up-day-fades_1d
idea: 129-01.b1.b1_thin-small-up-day-fades
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (932 of 932; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 5-bar move per case (vs coin drift): 0.00446231; t of the mean, cases of one day pooled: 0.967105 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: t <= -2 over >= 30 case-days)
- Supporting check: stronger-half minus weaker-half mean unusual move (split at median |forecast|): 0.00957083, passed: True
- Counts: case-days: 317, cases: 468
- Decided by: The t lies between -2 and 2 (or cannot be computed) with at least 30 case-days. No effect (common/verdicts.md): t in the idea's direction +0.967 (below 1), 317 cases (30 needed).
- Reading: Situation = close above the previous close in the same window and the recorded log volume ratio (recomputed from volumes where not recorded) below 0, short side, with bars whose previous close or 30-day volume mean cannot be known left out of the agreement; a case is the first short bet (forecast falling at least 2 points from its least-short level since the last bet, from 0 after flat or a side change) in each 5-bar grid cell of a window; drift is the coin's mean non-overlapping 5-bar return pooled over its windows; t is clustered by calendar day of the signal; the stronger half is |forecast| strictly above the median, the weaker half at or below it; fewer than 30 case-days gives 'not observable'.
- Size: unusual move +0.45 % (t 0.97, the cases of one day together: 317 days) per case over 5 bars, 0.044 of the coin's usual move (11.92 %); normal drift in its direction -0.72 %, total -0.27 %; 468 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.967 (below 1), 317 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/129-01.b1.b1_thin-small-up-day-fades_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/129-01.b1.b1_thin-small-up-day-fades_1d`
Measure: `measure.py`
