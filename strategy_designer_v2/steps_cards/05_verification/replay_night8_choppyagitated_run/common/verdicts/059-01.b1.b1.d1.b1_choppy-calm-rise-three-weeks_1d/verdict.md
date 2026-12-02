---
plan: 059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d
idea: 059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2253 of 2253; 90 % needed).
Evidence:
- Main measure: day-clustered t of the slope of 21-bar excess return (over normal drift) on forecast, grid cases with forecast > 0: 0.657524; slope t (day-clustered): 0.657524 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean excess t <= -2)
- Supporting check: mean 21-bar excess return of cases > 0: -0.0172101, passed: False
- Counts: cases: 74, distinct days: 37
- Decided by: Inconclusive: the slope's t (0.66) is between -2 and 2 and no giveback. No effect (common/verdicts.md): t in the idea's direction +0.658 (below 1), 74 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 21, 42, ... of each window) with forecast > 0 and a full 21-bar forward return in the window; normal drift is the coin's mean non-overlapping 21-bar return over all its windows; slope and mean t use day-clustered standard errors (cluster sums per calendar day, with the G/(G-1) correction); the plan's minimum of 30 cases over 20 days, if not reached, gives 'not observable'.
- Size: unusual move +2.16 % (t 0.92, the cases of one day together: 184 days) per case over 21 bars, 0.070 of the coin's usual move (24.05 %); normal drift in its direction +3.01 %, total +5.17 %; 246 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.658 (below 1), 74 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d`
Measure: `measure.py`
