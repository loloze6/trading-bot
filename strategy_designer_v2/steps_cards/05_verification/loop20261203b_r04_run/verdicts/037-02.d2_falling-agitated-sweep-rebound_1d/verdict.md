---
plan: 037-02.d2_falling-agitated-sweep-rebound_1d
idea: 037-02.d2_falling-agitated-sweep-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1201 of 1201; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return (vs coin's mean daily return), in-regime bars with forecast > 0: 0.00336878; t of the weighted mean, cases summed per day: 1.30044 (threshold: confirm: > 0 with t >= 2 and check passing; reject: < 0 with t <= -2)
- Supporting check: top half minus bottom half by forecast, mean next-day excess return: 0.00735686, passed: True
- Counts: days with forecast > 0 (in regime): 576, cases: 1182
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation = recorded raw product > 0 on a down day (price-based fall with range beyond the loss where no raw value); coin mean = mean of all 1-bar returns over all its windows; t = forecast-weighted mean over its day-clustered standard error (per day sum of forecast x (excess - mean), ratio-estimator SE); check = unweighted mean of the top floor(n/2) cases by forecast minus the bottom floor(n/2); fewer than 30 days with a case is treated as a minimum count, hence 'not observable'.
- Size: unusual move +0.17 % (t 0.70, the cases of one day together: 408 days) per case over 1 bars, 0.033 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.27 %; 762 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.300 (not below 1), 1182 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/037-02.d2_falling-agitated-sweep-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/037-02.d2_falling-agitated-sweep-rebound_1d`
Measure: `measure.py`
