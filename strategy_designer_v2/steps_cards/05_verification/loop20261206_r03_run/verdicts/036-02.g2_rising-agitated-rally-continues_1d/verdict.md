---
plan: 036-02.g2_rising-agitated-rally-continues_1d
idea: 036-02.g2_rising-agitated-rally-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (235 of 235; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move after a forecast rise of >= 2 points (long side): 0.00838412; t of the mean, same-day cases summed: 0.880093 (threshold: confirm: mean > 0 with day-clustered t >= 2 and check passing; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days)
- Supporting check: mean unusual move, cases above minus below median forecast: 0.00490409, passed: True
- Counts: cases: 206, distinct days: 147
- Decided by: The t lies between -2 and 2 (or does not match the mean's sign): inconclusive by the plan. No effect (common/verdicts.md): t in the idea's direction +0.880 (below 1), 206 cases (30 needed).
- Reading: A case is the first bet (forecast rise of >= 2 points from its lowest level since the last bet, from 0 after a flat) in each 3-bar grid cell counted from each window's first row, with its 3-bar return from that bar's close inside the window; the t clusters the deviations by UTC day with a D/(D-1) correction; the median split puts cases strictly above versus strictly below the median forecast, ties left out.
- Size: unusual move +0.84 % (t 0.88, the cases of one day together: 147 days) per case over 3 bars, 0.113 of the coin's usual move (8.79 %); normal drift in its direction +0.41 %, total +1.25 %; 206 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.880 (below 1), 206 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/036-02.g2_rising-agitated-rally-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/036-02.g2_rising-agitated-rally-continues_1d`
Measure: `measure.py`
