---
plan: 098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d
idea: 098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (649 of 649; 90 % needed).
Evidence:
- Main measure: mean unusual 2-bar move in the short direction against the coin's normal drift: 0.00720886; t of the mean, cases clustered by day: 2.32336 (threshold: confirm: mean > 0 with t >= 2 over >= 30 cases and gradient passes; reject: mean < 0 with t <= -2 over >= 30 cases)
- Supporting check: gradient: mean unusual move above median |forecast| minus below median: 0.00511545, passed: True
- Counts: cases: 537, days: 349
- Decided by: The mean unusual move is positive with t >= 2 over at least 30 cases, and the gradient check passes.
- Reading: Situation bars use the recorded lightness/near_high raw values (price recomputation where missing) and the day move from closes, bars whose prior close is not in the window being left out of the check; a case is the first short bet (rise of the short forecast by >=2 from its lowest level since the last bet, reset at flat or side change) in each 2-bar grid cell, its return taken from that bet bar's close over 2 bars within the window; the drift is the coin's mean 2-bar return on the grid over all its windows; the t clusters cases by UTC day with a D/(D-1) correction; the gradient splits cases strictly above and strictly below the median absolute forecast.
- Size: unusual move +0.72 % (t 2.33, the cases of one day together: 349 days) per case over 2 bars, 0.107 of the coin's usual move (7.25 %); normal drift in its direction -0.32 %, total +0.40 %; 537 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0071 on the check half (2022 onward) against +0.007209 on every window
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1.g2.g1_thin-volume-strong-close-fade_1d`
Measure: `measure.py`
