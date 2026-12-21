---
plan: 134-02.b2_deep-fall-rise-more-coins_1d
idea: 134-02.b2_deep-fall-rise-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess next-day return (forecast > 0): 0.00144951; day-clustered t of the weighted mean: 1.18107 (threshold: confirm: > 0 with t >= 2 and top-minus-bottom third > 0; reject: < 0 with t <= -2)
- Supporting check: mean excess, top third minus bottom third of forecasts: 0.00355156, passed: True
- Counts: distinct days with forecast > 0: 3057, bars with forecast > 0: 15348
- Decided by: The t of the weighted mean excess next-day return lies between -2 and 2.
- Reading: Situation bars are those with a raw scaled fall > 0 (price fall where the raw value is missing) and the expected side is long; the coin's mean daily return is over all its windows' one-bar returns; the t clusters weighted deviations by UTC day with a G/(G-1) correction; the thirds are split by forecast rank over all pooled cases (ties broken by coin then time) and compared on unweighted mean excess; the 200-day minimum counts distinct UTC days with a usable forecast > 0 case.
- Size: unusual move +0.03 % (t 0.29, the cases of one day together: 2489 days) per case over 1 bars, 0.007 of the coin's usual move (5.47 %); normal drift in its direction +0.17 %, total +0.20 %; 10218 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.181 (not below 1), 3057 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/134-02.b2_deep-fall-rise-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/134-02.b2_deep-fall-rise-more-coins_1d`
Measure: `measure.py`
