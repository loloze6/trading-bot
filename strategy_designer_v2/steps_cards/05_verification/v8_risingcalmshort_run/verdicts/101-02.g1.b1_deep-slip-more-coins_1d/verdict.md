---
plan: 101-02.g1.b1_deep-slip-more-coins_1d
idea: 101-02.g1.b1_deep-slip-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2479 of 2479; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess return on |forecast| (rising calm, forecast < 0, grid 0,10,20,...): -0.00265218; OLS slope t: -2.05927 (threshold: confirm: slope < 0 with t <= -2 and deepest third mean excess < 0; reject: slope > 0 with t >= +2)
- Supporting check: mean excess 10-bar return of deepest third of cases (largest |forecast|) below 0: -0.0143285, passed: True
- Counts: cases: 235, distinct days: 116
- Decided by: Confirm: the slope is negative with t <= -2 and the deepest third's mean excess return is below 0.
- Reading: Cases are grid bars (positions 0,10,20,... per window) with regime_trend 'rising', regime_agitation 'calm', forecast < 0 and a 10-bar forward close inside the window; the coin's mean 10-bar return is the mean over the same non-overlapping grid of all its windows; the deepest third is the round(n/3) cases with the largest |forecast| (stable sort); the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow.
- Size: unusual move -1.03 % (t -0.84, the cases of one day together: 200 days) per case over 10 bars, -0.060 of the coin's usual move (16.48 %); normal drift in its direction -1.34 %, total -2.36 %; 265 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure -0.002119 on the check half (2022 onward) against -0.002652 on every window
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/101-02.g1.b1_deep-slip-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/101-02.g1.b1_deep-slip-more-coins_1d`
Measure: `measure.py`
