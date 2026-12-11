---
plan: 060-01.d1.b2_wide-up-day-high-close-fade_1d
idea: 060-01.d1.b2_wide-up-day-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (267 of 267; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean excess next-bar gain of the short: 0.00136224; t of the weighted mean, cases of one day summed: 0.240553 (threshold: confirm: mean > 0 with t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman(|forecast|, excess next-day fall) > 0: -0.00954711, passed: False
- Counts: active bars (distinct days): 152, active bars: 267
- Decided by: t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.241 (below 1), 152 cases (30 needed).
- Reading: The situation is rebuilt per window as close > prior close and ((high-low)/close) / std(ddof=1) of the last 20 one-bar returns including bar t >= 2, active bars whose situation cannot be computed (first bars of a window) are left out of the agreement; the day-clustered t uses per-day sums of w*(x-mean) over sum(w) with a G/(G-1) correction, and the plan's 'fewer than 30 distinct days' minimum is applied as 'not observable'.
- Size: unusual move +0.06 % (t 0.12, the cases of one day together: 139 days) per case over 1 bars, 0.008 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.05 %; 241 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.241 (below 1), 152 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/060-01.d1.b2_wide-up-day-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/060-01.d1.b2_wide-up-day-high-close-fade_1d`
Measure: `measure.py`
