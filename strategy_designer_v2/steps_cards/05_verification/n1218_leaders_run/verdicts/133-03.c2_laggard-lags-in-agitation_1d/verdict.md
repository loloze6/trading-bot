---
plan: 133-03.c2_laggard-lags-in-agitation_1d
idea: 133-03.c2_laggard-lags-in-agitation
fit: exact
status: mismatch
---
Situation check: 48 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in agitated (387 of 387; 90 % needed).
- Decided by: Fewer than 90% of the bars with a non-zero forecast are bars where the gap's z-score is 2 or more with a negative forecast.
- Reading: Situation = gap (leaders = top ceil(n/3) of the other coins with data, mean 5-day log move, minus the coin's) with a rolling 60-bar z-score (min 20, current bar included) >= 2, short side; a case is the first negative-side bet (rise of at least 2 points) in each 5-bar grid cell, its return taken from that bar's close; the market is the equal-weight mean of the coin and other coins' simple 5-day returns; t is the mean over its standard error with deviations summed per day; 'larger' cases are those strictly above the median absolute forecast; fewer than 30 case-days is 'not observable'.
Plan: `steps_cards/03_test_plan/n1218_leaders_run/plans/133-03.c2_laggard-lags-in-agitation_1d.md`
Record: `steps_cards/04_backtest/n1218_leaders_run/backtests/133-03.c2_laggard-lags-in-agitation_1d`
Measure: `measure.py`
