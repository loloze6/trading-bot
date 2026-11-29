---
plan: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation_1d
idea: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of excess 5-bar forward return on forecast, pooled: 0.000548923; OLS slope t: 4.91241 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; at least 200 non-overlapping grid cases)
- Supporting check: none
- Counts: non-overlapping grid cases with a recorded forecast: 10848
- Decided by: The slope is positive with t >= 2 over at least 200 grid cases (confirm rule).
- Reading: Cases are grid bars 0,5,10,... of each window with t+5 in the window and a non-missing forecast (zero forecasts included); each coin's drift is the mean of its grid 5-bar returns over all its windows; the slope and its t come from a pooled OLS with an intercept.
- Size: unusual move +0.72 % (t 2.60, the cases of one day together: 2275 days) per case over 5 bars, 0.049 of the coin's usual move (12.26 %); normal drift in its direction -0.02 %, total +0.70 %; 7753 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation_1d.md`
Record: `steps_cards/04_backtest/night4_range_run/common/backtests/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation_1d`
Measure: `measure.py`
