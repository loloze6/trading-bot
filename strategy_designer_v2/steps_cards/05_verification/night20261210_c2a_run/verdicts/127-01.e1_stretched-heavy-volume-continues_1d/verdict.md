---
plan: 127-01.e1_stretched-heavy-volume-continues_1d
idea: 127-01.e1_stretched-heavy-volume-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (1532 of 1532; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of signals over the coin's mean 3-bar return: 0.0138348; day-clustered t of the mean: 2.4913 (threshold: confirm t >= 2 with positive forecast slope; reject t <= -2; else inconclusive; < 30 signal days not observable)
- Supporting check: slope of excess return on signal-bar forecast: -0.000275901, passed: False
- Counts: cases: 676, signal days: 499
- Decided by: t >= 2 but the forecast slope is at or below 0 (inconclusive rule).
- Reading: Cases are long bets (forecast rise >= 2 from its lowest positive level since the last bet, reset at flat), the first per 3-bar grid cell of each window with a full 3-bar return inside it; the coin's mean 3-bar return is on the non-overlapping grid of all its windows; the t is the day-clustered t (deviations summed per UTC day, G/(G-1) correction); the 30-case minimum is counted as distinct signal days; missing raw components are recomputed as (close/SMA20-1)/std of 20 daily returns and volume/mean of prior 30.
- Size: unusual move +1.38 % (t 2.49, the cases of one day together: 499 days) per case over 3 bars, 0.139 of the coin's usual move (9.12 %); normal drift in its direction +0.52 %, total +1.90 %; 676 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.491 (not below 1), 676 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-01.e1_stretched-heavy-volume-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-01.e1_stretched-heavy-volume-continues_1d`
Measure: `measure.py`
