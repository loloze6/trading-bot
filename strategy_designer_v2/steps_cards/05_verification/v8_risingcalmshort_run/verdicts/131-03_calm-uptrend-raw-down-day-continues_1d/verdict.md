---
plan: 131-03_calm-uptrend-raw-down-day-continues_1d
idea: 131-03_calm-uptrend-raw-down-day-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1387 of 1387; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-bar excess return (%) on forecast, rising calm grid bars, pooled: 0.0822058; OLS t of the slope: 0.822237 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases in the regime: 411, grid cases with a forecast below 0: 182
- Decided by: The slope's t = 0.82 lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.822 (below 1), 182 cases (30 needed).
- Reading: Grid at positions 0, 7, 14, ... of each window's rows with a full 7-bar forward return, then kept where regime_trend is rising and regime_agitation is calm; the coin's mean 7-bar return is taken over the same grid on all its windows (all regimes); the slope is ordinary least squares pooled over coins, its t = slope / standard error; the plan's minimum counts are applied as 'not observable'.
- Size: unusual move -0.12 % (t -0.19, the cases of one day together: 294 days) per case over 7 bars, -0.011 of the coin's usual move (14.20 %); normal drift in its direction -1.02 %, total -1.14 %; 433 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.822 (below 1), 182 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/131-03_calm-uptrend-raw-down-day-continues_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/131-03_calm-uptrend-raw-down-day-continues_1d`
Measure: `measure.py`
