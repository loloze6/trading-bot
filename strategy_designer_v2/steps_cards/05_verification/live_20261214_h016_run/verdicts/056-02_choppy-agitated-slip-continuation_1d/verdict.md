---
plan: 056-02_choppy-agitated-slip-continuation_1d
idea: 056-02_choppy-agitated-slip-continuation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1041 of 1041; 90 % needed).
Evidence:
- Main measure: mean drift-removed 20-day return, signed short, on grid bars with forecast < 0: -0.0331858; t of the mean, cases of one day summed: -0.687841 (threshold: confirm: mean > 0 with t >= 2 (and rank correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: Spearman(forecast, drift-removed forward 20-day return) on grid bars in regime with forecast <= 0: -0.0486941, passed: False
- Counts: cases: 48, distinct days: 31, grid bars in regime with forecast <= 0: 77
- Decided by: t between -2 and 2: inconclusive by the plan. No effect (common/verdicts.md): t in the idea's direction -0.688 (below 1), 48 cases (30 needed).
- Reading: The coin's mean 20-day return is the mean of its non-overlapping grid returns (positions 0, 20, 40... of each window) over all its windows; 'in the regime' is read as regime_trend == 'choppy' and regime_agitation == 'agitated'; the day-clustered t uses a D/(D-1) correction so it equals the ordinary t with one case per day; the minimum of 30 cases and 20 days is applied to the main measure's cases.
- Size: unusual move +2.13 % (t 0.78, the cases of one day together: 76 days) per case over 20 bars, 0.058 of the coin's usual move (24.94 %); normal drift in its direction -3.41 %, total -1.27 %; 96 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.688 (below 1), 48 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/056-02_choppy-agitated-slip-continuation_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/056-02_choppy-agitated-slip-continuation_1d`
Measure: `measure.py`
