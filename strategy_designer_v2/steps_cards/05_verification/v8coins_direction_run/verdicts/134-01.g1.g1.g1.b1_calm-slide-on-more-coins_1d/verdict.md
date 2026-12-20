---
plan: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins_1d
idea: 134-01.g1.g1.g1.b1_calm-slide-on-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: mean 10-bar short excess return weighted by |forecast|: 0.0257168; t of weighted mean, cases of a day summed: 1.9895 (threshold: confirm: weighted mean > 0 with t >= 2 and slope > 0; reject: weighted mean < 0 with t <= -2)
- Supporting check: OLS slope of short excess on |forecast|: -0.000791838, passed: False
- Counts: distinct case days: 80, cases: 135
- Decided by: The t lies between -2 and 2.
- Reading: The situation is recomputed from closes as the bar-two-days-back simple one-day return over the 20-bar standard deviation (ddof 1) of daily returns ending on that bar, and active bars where it cannot be computed (first bars of a window) are left out of the agreement; cases are every bar with forecast <= -2 (not gridded, not refiltered by regime, as the plan counts each bar), the coin's mean 10-bar return uses the non-overlapping grid of all its windows, and the t is the weighted mean over its day-clustered standard error.
- Size: unusual move +3.09 % (t 2.09, the cases of one day together: 70 days) per case over 10 bars, 0.207 of the coin's usual move (16.61 %); normal drift in its direction -0.69 %, total +2.40 %; 119 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.990 (not below 1), 80 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1.g1.b1_calm-slide-on-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1.g1.b1_calm-slide-on-more-coins_1d`
Measure: `measure.py`
