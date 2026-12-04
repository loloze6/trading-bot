---
plan: 105-02_fresh-lowest-close-rebound_1d
idea: 105-02_fresh-lowest-close-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2420 of 2420; 90 % needed).
Evidence:
- Main measure: Welch t of mean 5-day excess return, freshest-low third minus oldest-low third: 0.0215384; Welch t: 1.84874 (threshold: confirm t >= 2 with fresh-third mean excess > 0; reject t <= -2; at least 40 grid cases per third)
- Supporting check: fresh-low third mean 5-day excess return > 0: 0.0166201, passed: True
- Counts: grid cases in regime: 465, fresh-low third cases: 155, old-low third cases: 155
- Decided by: Inconclusive: the fresh-minus-old t lies between -2 and 2.
- Reading: Thirds are equal-count thirds (n//3 each) of the regime grid cases sorted by raw low_recency (ties broken by coin then timestamp), raw taken from the record or recomputed from closes where not recorded (latest occurrence of the 30-day low), the coin's mean over all its non-overlapping 5-bar grid returns of all windows is removed, and regime bars are those with regime_trend 'falling' and regime_agitation 'agitated'.
- Size: unusual move -0.65 % (t -0.97, the cases of one day together: 126 days) per case over 5 bars, -0.050 of the coin's usual move (11.13 %); normal drift in its direction +0.49 %, total -0.16 %; 164 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.849 (not below 1), 155 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r09_run/plans/105-02_fresh-lowest-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r09_run/backtests/105-02_fresh-lowest-close-rebound_1d`
Measure: `measure.py`
