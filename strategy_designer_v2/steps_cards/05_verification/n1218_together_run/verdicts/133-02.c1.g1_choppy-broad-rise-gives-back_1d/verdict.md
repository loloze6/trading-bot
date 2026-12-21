---
plan: 133-02.c1.g1_choppy-broad-rise-gives-back_1d
idea: 133-02.c1.g1_choppy-broad-rise-gives-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (2174 of 2174; 90 % needed).
Evidence:
- Main measure: mean signed 5-bar excess return over the coin's drift, short side: -0.000188854; t of the mean, cases summed per day: -0.0316668 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 independent case-days)
- Supporting check: larger-|forecast| half minus smaller half, mean signed excess (Welch t 0.999): 0.00861146, passed: True
- Counts: independent case-days: 401, cases: 845
- Decided by: The main t lies between -2 and 2 (or cannot be computed): the inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -0.032 (below 1), 401 cases (30 needed).
- Reading: Bets are short-side forecast moves of >= 2 points from the least-short level since the last bet (reset at flat or side change), first bet per 5-bar grid cell from each window's first row, cases without 5 bars left in the window dropped; the t clusters deviations by UTC day; the supporting split puts |forecast| above the median in the larger half and at or below it in the smaller, passing when the difference is above 0; in the situation check the others-up share uses the recorded broad_share raw value where present, else the other coins' closes, and active bars lacking 3 bars of history are left out.
- Size: unusual move -0.02 % (t -0.03, the cases of one day together: 401 days) per case over 5 bars, -0.004 of the coin's usual move (12.20 %); normal drift in its direction -0.70 %, total -0.72 %; 845 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.032 (below 1), 401 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-02.c1.g1_choppy-broad-rise-gives-back_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02.c1.g1_choppy-broad-rise-gives-back_1d`
Measure: `measure.py`
