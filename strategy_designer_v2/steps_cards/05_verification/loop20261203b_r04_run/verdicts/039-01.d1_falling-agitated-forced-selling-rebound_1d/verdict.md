---
plan: 039-01.d1_falling-agitated-forced-selling-rebound_1d
idea: 039-01.d1_falling-agitated-forced-selling-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (in-regime, forecast > 0, pooled): 0.000227824; t of slope, clustered by day: 0.929259 (threshold: confirm: slope > 0 with t >= 2 and mean excess > 0; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean excess next-day return (in-regime, forecast > 0) > 0: 0.000792874, passed: True
- Counts: in-regime bars with forecast > 0: 1187, distinct days: 576
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.929 (below 1), 576 cases (30 needed).
- Reading: Situation bars are those with the recorded raw FallCloseLocation value > 0 (prices: close below the previous close and below the high, when the raw value is missing) and the side is forecast > 0; the slope's t uses OLS with standard errors clustered by UTC calendar day (CR1 correction); the coin's mean daily return is over every within-window next-day return of all its windows; the plan's 'fewer than 30 cases' rule is reported as 'not observable' as the workflow requires.
- Size: unusual move +0.03 % (t 0.11, the cases of one day together: 414 days) per case over 1 bars, 0.003 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 768 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.929 (below 1), 576 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/039-01.d1_falling-agitated-forced-selling-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/039-01.d1_falling-agitated-forced-selling-rebound_1d`
Measure: `measure.py`
