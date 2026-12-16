---
plan: 122-01.c1_floor-break-slides-slowly_1d
idea: 122-01.c1_floor-break-slides-slowly
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (68 of 68; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean short unusual 20-bar move of break bets: 0.0348132; t of the weighted mean, cases of a day summed: 1.20951 (threshold: confirm: mean > 0 with t >= 2 and bounce check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean 2-bar return minus 2-bar drift (bounce) > 0: 0.0074817, passed: True
- Counts: cases: 38, distinct days: 32
- Decided by: The t lies between -2 and 2 (or the sign and t disagree), which the plan calls inconclusive.
- Reading: Situation = a close below the lowest low of the 20 prior bars on this bar or within the 19 bars before (the 20-bar hold), bars without enough history left out; cases = short bets (rise of the short forecast >= 2 points from its lowest level since the last bet) on bars whose recorded regime is rising and calm, the first per 20-bar grid cell of each window; the bounce check is the unweighted mean over the same cases; the plan's under-30 rule is applied as 'not observable'.
- Size: unusual move +3.31 % (t 1.34, the cases of one day together: 32 days) per case over 20 bars, 0.119 of the coin's usual move (23.02 %); normal drift in its direction -2.78 %, total +0.54 %; 38 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.210 (not below 1), 38 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/122-01.c1_floor-break-slides-slowly_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/122-01.c1_floor-break-slides-slowly_1d`
Measure: `measure.py`
