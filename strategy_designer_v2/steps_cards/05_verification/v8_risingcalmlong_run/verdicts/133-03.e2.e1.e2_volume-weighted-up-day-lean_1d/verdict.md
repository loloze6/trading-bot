---
plan: 133-03.e2.e1.e2_volume-weighted-up-day-lean_1d
idea: 133-03.e2.e1.e2_volume-weighted-up-day-lean
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1669 of 1669; 90 % needed).
Evidence:
- Main measure: OLS slope of next-10-bar return minus the coin's mean 10-bar return, on the forecast, rising-calm grid bars: 0.00317211; OLS slope t, cases on the same day summed: 1.61605 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: grid cases in the regime: 301, grid cases with forecast above 0: 149, days: 132
- Decided by: Inconclusive rule: -2 < t < 2 (neither confirm nor reject is met).
- Reading: Situation = raw lean > 0 with a positive forecast (recomputed from prices where the raw value is missing); the coin's mean 10-bar return is taken on every window's non-overlapping 10-bar grid (all bars, any regime); the day-clustered t sums the cases' score terms by UTC date with a G/(G-1) correction; a grid case needs a forward close in the same window and a finite forecast.
- Size: unusual move +3.78 % (t 2.53, the cases of one day together: 184 days) per case over 10 bars, 0.228 of the coin's usual move (17.10 %); normal drift in its direction +1.81 %, total +5.59 %; 238 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.616 (not below 1), 149 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2.e1.e2_volume-weighted-up-day-lean_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2.e1.e2_volume-weighted-up-day-lean_1d`
Measure: `measure.py`
