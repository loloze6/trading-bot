---
plan: 107-01_light-retest-heavy-low-shrink_1d
idea: 107-01_light-retest-heavy-low-shrink
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (17 of 17; 90 % needed).
Evidence:
- Main measure: mean 5-bar unusual move of cases (return minus coin's mean 5-bar return): 0.00957458; t of the mean, cases of one day summed: 0.509359 (threshold: confirm: mean > 0 with t >= 2 and rank correlation > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman rank correlation of forecast at signal vs unusual move: 0.404467, passed: True
- Counts: cases: 15, distinct days: 15
- Decided by: Minimum count not reached: 15 cases (30 needed) on 15 distinct days (20 needed).
- Reading: The situation is checked on active bars with at least 50 prior bars in their window (30-day low plus the low day's 20-day volume mean), others are left out of the check; the 30-day low is the lowest low of bars t-30..t-1 (earliest bar on ties), 'near' is a close within +/-2 % of it, 'heavy' is the low day's volume at least 1.5x the mean of its 20 prior bars, 'lighter' is today's volume below the low day's; a case is the first bet (forecast rise of >=2 points from its lowest level since the last bet, from 0 after flat) in each 5-bar grid cell from each window's first row, cases whose 5-bar return leaves the window are dropped, and the t is the t of the mean of the per-day summed unusual moves.
- Size: unusual move +0.96 % (t 0.53, the cases of one day together: 15 days) per case over 5 bars, 0.091 of the coin's usual move (11.22 %); normal drift in its direction +0.68 %, total +1.64 %; 15 cases
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/107-01_light-retest-heavy-low-shrink_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/107-01_light-retest-heavy-low-shrink_1d`
Measure: `measure.py`
