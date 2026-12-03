---
plan: 066-01_choppy-calm-low-close-continues_1d
idea: 066-01_choppy-calm-low-close-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2506 of 2506; 90 % needed).
Evidence:
- Main measure: mean forecast-weighted de-drifted next-day return g: -0.0013598; t of the mean, cases of one day summed: -0.815887 (threshold: confirm: mean g > 0 with t >= 2 and supporting check passing; reject: mean g < 0 with t <= -2)
- Supporting check: de-drifted next-day return, most negative third minus least negative third (Welch t 1.710): 0.00382745, passed: False
- Counts: regime bars: 2490, distinct days: 1239
- Decided by: Inconclusive rule: the t of g lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.816 (below 1), 1239 cases (30 needed).
- Reading: Situation check: active bars (forecast != 0) must have a close below the day's high (raw close location > 0) and a negative forecast, the regime being left to the regime columns; the minimum counts are taken on the main measure's cases (choppy-calm bars with non-zero forecast and a next-day return in the window), the thirds are cut by rank on all choppy-calm bars with a next-day return pooled over coins, and the t sums the deviations of one UTC day before the standard error.
- Size: unusual move -0.18 % (t -0.92, the cases of one day together: 681 days) per case over 1 bars, -0.035 of the coin's usual move (4.63 %); normal drift in its direction -0.07 %, total -0.25 %; 1128 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.816 (below 1), 1239 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/066-01_choppy-calm-low-close-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/066-01_choppy-calm-low-close-continues_1d`
Measure: `measure.py`
