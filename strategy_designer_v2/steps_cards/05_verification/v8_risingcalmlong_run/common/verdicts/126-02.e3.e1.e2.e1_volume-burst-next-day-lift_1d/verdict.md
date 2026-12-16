---
plan: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d
idea: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1021 of 1021; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast, rising calm up days: 0.000557765; OLS slope t: 4.22395 (threshold: confirm: slope > 0 with t >= 2 and top-third minus zero > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess next-day return, top-third forecast minus zero forecast: 0.00686147, passed: True
- Counts: up-day cases in the regime: 2630, cases with forecast above 0: 1017
- Decided by: Confirm rule: the slope is positive with t >= 2 and the top-third minus zero-forecast difference is above 0.
- Reading: Up days for the check are close above the prior close inside the window (first bar of each window left out) with the raw volume ratio above 0 and forecast > 0; cases are bars with regime 'trending' and regime_trend 'rising' and regime_agitation 'calm', pooled over coins, every bar (1-bar grid); the top third is the round(n/3) cases with the largest forecast among all cases.
- Size: unusual move +0.11 % (t 0.46, the cases of one day together: 462 days) per case over 1 bars, 0.023 of the coin's usual move (5.19 %); normal drift in its direction +0.16 %, total +0.27 %; 681 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d`
Measure: `measure.py`
