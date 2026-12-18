---
plan: 137-02_deep-heavy-breakout-delayed-follow_4h
idea: 137-02_deep-heavy-breakout-delayed-follow
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess 3-bar return of the bets: 0.00172721; t of the mean, cases of one day summed: 2.2899 (threshold: confirm: > 0 with t >= 2 (and top-minus-bottom third > 0); reject: < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean excess 3-bar return (ranked by forecast): 0.00272399, passed: True
- Counts: separate days with cases: 2847, cases: 12609
- Decided by: The forecast-weighted mean excess 3-bar return is positive with t >= 2 and the top-third minus bottom-third difference is above 0.
- Reading: Cases are the first bet (long forecast rising >= 2 points from its lowest level since the last bet, from 0 after a flat) in each 3-bar grid cell from each window's first row; the coin mean is over the non-overlapping 3-bar grid of all its windows; t is the day-clustered t of the forecast-weighted mean (weighted deviations summed per UTC day); the thirds are n//3 cases by forecast, compared on unweighted means; fewer than 100 days gives 'not observable'.
- Size: unusual move +0.12 % (t 1.71, the cases of one day together: 2847 days) per case over 3 bars, 0.028 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total +0.20 %; 12609 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.000429 on the check half (2022 onward) against +0.001727 on every window
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/137-02_deep-heavy-breakout-delayed-follow_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/137-02_deep-heavy-breakout-delayed-follow_4h`
Measure: `measure.py`
