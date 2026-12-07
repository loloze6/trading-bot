---
plan: 087-02.b2.e1_scaled-push-next-day-continuation_1d
idea: 087-02.b2.e1_scaled-push-next-day-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (regime, forecast > 0): 0.00411361; day-clustered t of the weighted mean: 1.90316 (threshold: confirm: > 0 with day-clustered t >= 2 and slope > 0; reject: < 0 with t <= -2, or slope < 0 with t <= -2)
- Supporting check: OLS slope of next-day excess return on forecast > 0: 0.000245518, passed: True
- Counts: cases: 2132, distinct days: 1055
- Decided by: Inconclusive rule: neither the confirm rule (mean > 0, t >= 2, slope > 0) nor the reject rule is met (mean 0.00411, t 1.9, slope 0.0002455183711508312).
- Reading: Situation = raw push (3-day return / 30-day std) > 0 with a long forecast, recomputed from prices where unrecorded; regime = regime_trend 'rising' and regime_agitation 'agitated'; excess = next close-to-close return minus the coin's mean daily return over all its windows; t of the weighted mean and of the slope are day-clustered (each day's cases summed into one); counts below the minimum give 'not observable'.
- Size: unusual move +0.24 % (t 1.08, the cases of one day together: 548 days) per case over 1 bars, 0.052 of the coin's usual move (5.34 %); normal drift in its direction +0.13 %, total +0.37 %; 963 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.903 (not below 1), 2132 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/087-02.b2.e1_scaled-push-next-day-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b2.e1_scaled-push-next-day-continuation_1d`
Measure: `measure.py`
