---
plan: 059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d
idea: 059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2183 of 2183; 90 % needed).
Evidence:
- Main measure: day-clustered t of the slope of 21-bar excess return (over normal drift) on forecast, grid cases with forecast > 0: 0.614645; slope t (day-clustered): 0.614645 (threshold: confirm: slope t >= 2 and mean excess > 0; reject: slope t <= -2 or mean excess t <= -2)
- Supporting check: mean 21-bar excess return of cases > 0: -0.0180357, passed: False
- Counts: cases: 67, distinct days: 29
- Decided by: Inconclusive: the slope's t (0.61) is between -2 and 2 and no giveback. No effect (common/verdicts.md): t in the idea's direction +0.615 (below 1), 67 cases (30 needed).
- Reading: Cases are grid bars (positions 0, 21, 42, ... of each window) with forecast > 0 and a full 21-bar forward return in the window; normal drift is the coin's mean non-overlapping 21-bar return over all its windows; slope and mean t use day-clustered standard errors (cluster sums per calendar day, with the G/(G-1) correction); the plan's minimum of 30 cases over 20 days, if not reached, gives 'not observable'.
- Size: unusual move +0.13 % (t 0.06, the cases of one day together: 169 days) per case over 21 bars, 0.005 of the coin's usual move (28.09 %); normal drift in its direction +4.23 %, total +4.35 %; 242 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.615 (below 1), 67 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/backtests/059-01.b1.b1.d1.b1_choppy-calm-rise-three-weeks_1d`
Measure: `measure.py`
