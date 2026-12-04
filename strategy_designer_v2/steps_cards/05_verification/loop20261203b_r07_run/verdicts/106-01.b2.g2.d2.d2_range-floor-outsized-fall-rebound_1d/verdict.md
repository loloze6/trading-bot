---
plan: 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound_1d
idea: 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (637 of 637; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move per long bet case: 0.00141689; day-clustered t: 0.246264 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and top-minus-bottom difference > 0); reject: t <= -2)
- Supporting check: top-half minus bottom-half mean unusual move (Welch t): 2.06916, passed: True
- Counts: cases: 360, distinct days: 270, top half cases: 180, bottom half cases: 180
- Decided by: Neither confirm nor reject rule met (main t between -2 and 2 or mean not > 0), so inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.246 (below 1), 180 cases (30 needed).
- Reading: Situation read from raw fall_usual (sign of the day's return) and depth_below_ma (<0 = close below SMA200) on bars with forecast != 0, expected long; a case is the first long bet (forecast rise >= 2 from its lowest positive level since the last bet, from 0 after flat, reset at each window start) in each 3-bar grid cell of its window, its return taken from that bet's close over 3 bars inside the window, minus the coin's mean non-overlapping 3-bar grid return over all its windows; the t clusters deviations by UTC day with a G/(G-1) correction; halves split by forecast at the signal ranked descending, n//2 each with the median case dropped when n is odd; the plan's day and half minimums are treated as minimum counts giving 'not observable'.
- Size: unusual move +0.14 % (t 0.25, the cases of one day together: 270 days) per case over 3 bars, 0.022 of the coin's usual move (8.56 %); normal drift in its direction +0.52 %, total +0.66 %; 360 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.246 (below 1), 180 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound_1d`
Measure: `measure.py`
