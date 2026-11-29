---
plan: 092-01_long-up-run-pause-continues_4h
idea: 092-01_long-up-run-pause-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 18-bar move per case (long, minus coin's mean 18-bar return): -0.000861671; t of the mean, cases of one day grouped: -0.468837 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move of runs >= 4 up bars minus runs of 1-2 up bars (Welch t) (Welch t = 3.558): 0.0087815, passed: True
- Counts: cases: 7503, distinct days: 1931, cases runs >= 4: 1641, cases runs 1-2: 4346
- Decided by: The t of the mean unusual move is between -2 and 2: inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -0.469 (below 1), 1641 cases (30 needed).
- Reading: Situation = close below previous close after >= 1 consecutive rising closes (recomputed from closes in the window, the recorded raw count on a window's first bar), long side; cases = forecast bets (rise >= 2 points from its lowest level since the last bet, from 0 after flat), the first bet per 18-bar grid cell of each window, needing 18 bars ahead in the window; run length from the recorded raw count; day-clustered t with D/(D-1) correction; the plan's minimum counts lead to 'not observable' as instructed.
- Size: unusual move -0.09 % (t -0.47, the cases of one day together: 1931 days) per case over 18 bars, -0.006 of the coin's usual move (9.40 %); normal drift in its direction +0.73 %, total +0.64 %; 7503 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.469 (below 1), 1641 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/092-01_long-up-run-pause-continues_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/092-01_long-up-run-pause-continues_4h`
Measure: `measure.py`
