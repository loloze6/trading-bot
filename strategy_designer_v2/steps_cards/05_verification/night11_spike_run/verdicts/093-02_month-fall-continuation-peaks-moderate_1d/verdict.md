---
plan: 093-02_month-fall-continuation-peaks-moderate_1d
idea: 093-02_month-fall-continuation-peaks-moderate
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean drift-adjusted 3-day return in the short direction: 0.00324432; t of the weighted mean, cases of one day taken together: 1.15495 (threshold: confirm: > 0 with t >= 2; reject: t <= -2)
- Supporting check: Welch t, drift-adjusted 3-day fall, moderate minus extreme depth: -0.0432557, passed: False
- Counts: days with short cases: 964, short cases: 4661, moderate cases: 2477, extreme cases: 1082
- Decided by: Inconclusive: neither the confirm rule (both t >= 2 on the right side) nor a reject rule (a t <= -2) is met.
- Reading: Weights are |forecast| on grid bars with forecast < 0; the day-clustered t sums the weighted deviations per UTC day; moderate is -15 < fall post_pipeline_value <= -5 and extreme <= -15 among grid bars in the 'trending' regime; the normal drift is each coin's mean 3-day grid return over all its windows; a reject rule is checked before the confirm rule.
- Size: unusual move +0.12 % (t 0.50, the cases of one day together: 1444 days) per case over 3 bars, 0.007 of the coin's usual move (9.13 %); normal drift in its direction -0.28 %, total -0.16 %; 2981 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.155 (not below 1), 964 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/093-02_month-fall-continuation-peaks-moderate_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/093-02_month-fall-continuation-peaks-moderate_1d`
Measure: `measure.py`
