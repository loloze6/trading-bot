---
plan: 096-02.c2_calm-uptrend-ten-day-slide-continues_1d
idea: 096-02.c2_calm-uptrend-ten-day-slide-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (361 of 361; 90 % needed).
Evidence:
- Main measure: mean unusual 15-bar move per short case, short direction: 0.014244; t of the mean, cases of one day taken together: 0.919678 (threshold: confirm: mean > 0 with day-clustered t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman(|forecast| at signal, unusual move) > 0: -0.154241, passed: False
- Counts: cases: 92, separate days: 74
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.920 (below 1), 92 cases (30 needed).
- Reading: A case is the first short bet (forecast magnitude rising >= 2 points from its lowest level since the last bet, reset to 0 after a flat or side change) in each 15-bar grid cell counted from each window's first row, with a full 15-bar forward return inside the window; normal drift is the coin's mean non-overlapping 15-bar return over all its windows; the t is the day-clustered t with a G/(G-1) correction; forecast size is |forecast| at the signal bar; the situation check counts an active bar as agreeing when the raw scaled 10-day return is <= -1 and the forecast is negative.
- Size: unusual move +1.42 % (t 0.93, the cases of one day together: 74 days) per case over 15 bars, 0.139 of the coin's usual move (17.69 %); normal drift in its direction -1.95 %, total -0.53 %; 92 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.920 (below 1), 92 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/096-02.c2_calm-uptrend-ten-day-slide-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/096-02.c2_calm-uptrend-ten-day-slide-continues_1d`
Measure: `measure.py`
