---
plan: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues_1d
idea: 067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1069 of 1069; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean 7-bar short-side excess return: 0.0119818; t of the weighted mean, cases of one day taken together: 1.06723 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: deeper minus shallower half (median |forecast|) mean short-side excess return: -0.0412704, passed: False
- Counts: independent case-days: 90, cases: 148, deeper-half cases: 74, shallower-half cases: 74
- Decided by: Inconclusive rule: t between -2 and 2 (neither the confirm nor the reject rule is met).
- Reading: Situation = raw 30-bar return (last_history_value of month_fall, recomputed from the window's closes where not recorded) below 0 with forecast below 0; drift = the coin's mean 7-bar return over all grid cells of all its windows; the t of the |forecast|-weighted mean uses a day-clustered standard error (per-day sums of w*(x-mean), with G/(G-1) correction, over the sum of weights); the deeper half is the cases with |forecast| strictly above the median, the shallower half the rest, each half's mean unweighted; the 30 case-days minimum is reported as 'not observable'.
- Size: unusual move +2.05 % (t 1.77, the cases of one day together: 118 days) per case over 7 bars, 0.140 of the coin's usual move (13.78 %); normal drift in its direction -1.01 %, total +1.04 %; 152 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.067 (not below 1), 74 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/067-02.b1.b1.g1.b1_agitated-chop-monthly-fall-continues_1d`
Measure: `measure.py`
