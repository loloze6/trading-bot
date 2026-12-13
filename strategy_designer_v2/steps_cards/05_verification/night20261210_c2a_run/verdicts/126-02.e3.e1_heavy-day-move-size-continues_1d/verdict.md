---
plan: 126-02.e3.e1_heavy-day-move-size-continues_1d
idea: 126-02.e3.e1_heavy-day-move-size-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (169 of 169; 90 % needed).
Evidence:
- Main measure: slope of 5-bar unusual forward return on forecast at signal bar: 0.00326823; slope t (day-clustered): 1.21946 (threshold: slope t >= 2 (with mean unusual move > 0) confirms; slope t <= -2 rejects)
- Supporting check: mean unusual 5-bar move of cases: 0.0333443, passed: True
- Counts: cases: 112, distinct days: 104
- Decided by: The slope's t lies between -2 and 2.
- Reading: Volume ratio recomputed inside each window as volume over the mean of the prior 30 bars' volume, falling back to the detector's 'trending' regime on the first 30 bars of a window; up day from the scaled_rise raw value (> 0), else the close-to-close return; a case is the first long bet (forecast rise >= 2 from its lowest level since the last bet, reset at flat) in each 5-bar grid cell from the window's first row; slope t is OLS with standard errors clustered by UTC day (CR1 factor G/(G-1)).
- Size: unusual move +3.33 % (t 2.08, the cases of one day together: 104 days) per case over 5 bars, 0.253 of the coin's usual move (11.73 %); normal drift in its direction +0.77 %, total +4.10 %; 112 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.219 (not below 1), 112 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/126-02.e3.e1_heavy-day-move-size-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02.e3.e1_heavy-day-move-size-continues_1d`
Measure: `measure.py`
