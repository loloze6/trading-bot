---
plan: 100-02_recovered-fall-weeks-decline_1d
idea: 100-02_recovered-fall-weeks-decline
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (5 of 5; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 20-bar move per case (return minus coin drift): 0.0746752; t of the mean, cases clustered by day: 2.52938 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: slope of short-direction unusual move on fall size (-shock), t: 0.903422, passed: False
- Counts: cases: 5, distinct days: 4
- Decided by: Fewer than 30 cases or fewer than 30 distinct days (the plan's minimum counts).
- Reading: Situation checked as fall component (recorded shock value, else recomputed) <= -2 and close location (close-low)/(high-low) >= 0.5 on short forecasts; a case is the first short bet (forecast rise of >= 2 points on the short side from its lowest level since the last bet) in each 20-bar grid cell of a window, and t-statistics cluster cases by UTC day with a G/(G-1) correction.
- Size: unusual move +7.47 % (t 2.92, the cases of one day together: 4 days) per case over 20 bars, 0.741 of the coin's usual move (21.32 %); normal drift in its direction -3.56 %, total +3.90 %; 5 cases
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/100-02_recovered-fall-weeks-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/100-02_recovered-fall-weeks-decline_1d`
Measure: `measure.py`
