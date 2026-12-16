---
plan: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d
idea: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (691 of 691; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast, rising calm up days: 0.000828638; OLS slope t: 4.71016 (threshold: confirm: slope > 0 with t >= 2 and top-third minus zero > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean excess next-day return, top-third forecast minus zero forecast: 0.0112113, passed: True
- Counts: up-day cases in the regime: 1672, cases with forecast above 0: 688
- Decided by: Confirm rule: the slope is positive with t >= 2 and the top-third minus zero-forecast difference is above 0.
- Reading: Up days for the check are close above the prior close inside the window (first bar of each window left out) with the raw volume ratio above 0 and forecast > 0; cases are bars with regime 'trending' and regime_trend 'rising' and regime_agitation 'calm', pooled over coins, every bar (1-bar grid); the top third is the round(n/3) cases with the largest forecast among all cases.
- Size: unusual move +0.36 % (t 1.23, the cases of one day together: 346 days) per case over 1 bars, 0.080 of the coin's usual move (5.32 %); normal drift in its direction +0.19 %, total +0.54 %; 460 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0004565 on the check half (2022 onward) against +0.0008286 on every window
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/126-02.e3.e1.e2.e1_volume-burst-next-day-lift_1d`
Measure: `measure.py`
