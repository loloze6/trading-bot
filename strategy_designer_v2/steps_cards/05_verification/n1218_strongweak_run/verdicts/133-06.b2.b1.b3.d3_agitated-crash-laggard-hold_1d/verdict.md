---
plan: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d
idea: 133-06.b2.b1.b3.d3_agitated-crash-laggard-hold
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (372 of 372; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar return of long cases over the coin's normal 3-bar drift: 0.0128057; t of the mean, deviations summed per day: 1.37838 (threshold: confirm: mean > 0 with day-clustered t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-bar return on the market's one-day fall (-crash raw): 0.429567, passed: True
- Counts: crash days carrying cases: 143, cases: 327
- Decided by: |t| < 2 (or t undefined): inconclusive.
- Reading: Cases are long bets (forecast rise >= 2 points from its lowest long level since the last bet), the first bet of each 3-bar grid cell per window; the market's move is the mean one-day log move of the 12 coins (recorded raw values, recomputed from closes where missing); the day-clustered t uses deviations summed per UTC day with a D/(D-1) correction; the plan's 30-crash-day minimum is applied as 'not observable'.
- Size: unusual move +1.28 % (t 1.38, the cases of one day together: 143 days) per case over 3 bars, 0.151 of the coin's usual move (8.84 %); normal drift in its direction +0.25 %, total +1.53 %; 327 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.378 (not below 1), 143 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1.b3.d3_agitated-crash-laggard-hold_1d`
Measure: `measure.py`
