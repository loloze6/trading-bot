---
plan: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d
idea: 074-01.b1.g2.d1_calm-downtrend-relief-fade-week
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1505 of 1505; 90 % needed).
Evidence:
- Main measure: mean unusual 5-day move per short case (signed for a short), day-clustered t: 0.000811602; t of the mean, cases of one day together: 0.177802 (threshold: confirm: mean > 0 with t >= 2.0; reject: mean < 0 with t <= -2.0)
- Supporting check: OLS slope of unusual move on abs forecast (t=1.679): 0.000821322, passed: False
- Counts: cases: 986, distinct days: 479
- Decided by: Inconclusive: main t is between -2 and 2 (or undefined) and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.178 (below 1), 986 cases (30 needed).
- Reading: Situation = up close after a down close (raw run_depth > 0 where recorded), short side, regime not checked; a case is the first short bet (forecast magnitude rising >= 2 points from its lowest short level since the last bet, reset at flat/long) in each 5-bar grid cell from each window's first row; drift = coin's mean non-overlapping 5-bar return over all its windows; main t clusters deviations by UTC day (with G/(G-1) correction); slope t is plain OLS (the plan gives no clustering for it); fewer than 30 cases or 30 days is 'not observable'.
- Size: unusual move +0.08 % (t 0.18, the cases of one day together: 479 days) per case over 5 bars, 0.007 of the coin's usual move (11.22 %); normal drift in its direction -0.39 %, total -0.31 %; 986 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.178 (below 1), 986 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/074-01.b1.g2.d1_calm-downtrend-relief-fade-week_1d`
Measure: `measure.py`
