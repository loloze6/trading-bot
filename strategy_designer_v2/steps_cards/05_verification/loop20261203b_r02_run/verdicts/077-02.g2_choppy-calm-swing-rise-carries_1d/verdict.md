---
plan: 077-02.g2_choppy-calm-swing-rise-carries_1d
idea: 077-02.g2_choppy-calm-swing-rise-carries
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1477 of 1477; 90 % needed).
Evidence:
- Main measure: mean unusual 7-bar move after a bet (return minus coin's mean 7-bar return): 0.00531474; t of the mean, cases of one day taken together: 0.40366 (threshold: confirm: mean > 0 with t >= 2 over at least 30 cases; reject: mean < 0 with t <= -2 over at least 30 cases)
- Supporting check: upper-half minus lower-half mean unusual move (split at median forecast): 0.0501408, passed: True
- Counts: cases: 182, distinct days: 146
- Decided by: t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.404 (below 1), 182 cases (30 needed).
- Reading: Situation = raw swing_scaled_rise value > 0 (recomputed as the 14-day return's sign where not recorded) with a long forecast; a bet is a forecast rise >= 2 from its lowest positive level since the last bet (reset to 0 when flat), the first bet in each 7-bar cell from each window's first row is the case, cases without 7 bars ahead in the window are dropped; the day-clustered t uses per-day summed deviations with a G/(G-1) correction; the upper half is forecast > median, the lower half forecast <= median; fewer than 30 cases or 20 distinct days is treated as a minimum count (not observable).
- Size: unusual move +0.53 % (t 0.41, the cases of one day together: 146 days) per case over 7 bars, 0.012 of the coin's usual move (13.11 %); normal drift in its direction +0.74 %, total +1.27 %; 182 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.404 (below 1), 182 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/077-02.g2_choppy-calm-swing-rise-carries_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/077-02.g2_choppy-calm-swing-rise-carries_1d`
Measure: `measure.py`
