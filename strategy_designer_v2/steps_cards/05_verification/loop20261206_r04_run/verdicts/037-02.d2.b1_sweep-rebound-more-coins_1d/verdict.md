---
plan: 037-02.d2.b1_sweep-rebound-more-coins_1d
idea: 037-02.d2.b1_sweep-rebound-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1333 of 1333; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (vs coin's all-window mean daily return): 0.00459604; t of the weighted mean, cases of one day summed: 1.48301 (threshold: confirm: > 0 with t >= 2 and upper half beats lower half; reject: < 0 with t <= -2)
- Supporting check: mean excess return, upper-half minus lower-half forecast: 0.00633757, passed: True
- Counts: cases: 1316, distinct days: 555
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule.
- Reading: Situation = bars whose raw FallTimesRangeExcess value (recomputed from prices where not recorded) is > 0 on a closing fall, expected side long; minimum counts read as both 'at least 30 cases' and 'at least 20 distinct days' being required, a shortfall in either giving 'not observable'; the median split puts cases with forecast > median in the upper half and <= median in the lower half (unweighted means); the day-clustered t sums each day's weighted deviations from the weighted mean, with a G/(G-1) small-sample factor.
- Size: unusual move +0.41 % (t 1.42, the cases of one day together: 399 days) per case over 1 bars, 0.082 of the coin's usual move (5.20 %); normal drift in its direction +0.10 %, total +0.51 %; 857 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.483 (not below 1), 1316 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/037-02.d2.b1_sweep-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/037-02.d2.b1_sweep-rebound-more-coins_1d`
Measure: `measure.py`
