---
plan: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d
idea: 023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of next-3-bar excess return (vs coin mean 3-bar return) on forecast: 0.000431591; OLS slope t: 5.40232 (threshold: confirm: slope > 0 with t >= 2.0; reject: slope < 0 with t <= -2.0; at least 300 nonzero-forecast grid cases)
- Supporting check: none
- Counts: grid cases with a nonzero forecast: 17755, grid cases in regression: 17763
- Decided by: the slope is positive with t >= 2.0 on at least 300 nonzero-forecast grid cases (confirm rule)
- Reading: the regression is OLS with an intercept on all grid cases with a valid next-3-bar return (zero forecasts included); the coin's mean 3-bar return is the mean of its grid returns over all windows; a shortfall of the plan's 300-case minimum is reported as 'not observable' per the workflow
- Size: unusual move +0.54 % (t 2.49, the cases of one day together: 2058 days) per case over 3 bars, 0.053 of the coin's usual move (9.21 %); normal drift in its direction +0.12 %, total +0.65 %; 6206 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night4_range_run/plans/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d.md`
Record: `steps_cards/04_backtest/night4_range_run/common/backtests/023-03_flatter-range-stronger-reversion.d2_monthly-return-momentum-continuation.d1_momentum-near-the-60-day-high.b2_near-high-momentum-three-days_1d`
Measure: `measure.py`
