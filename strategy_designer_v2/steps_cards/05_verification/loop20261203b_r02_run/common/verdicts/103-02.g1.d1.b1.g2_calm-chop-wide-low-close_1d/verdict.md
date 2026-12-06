---
plan: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d
idea: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1964 of 1964; 90 % needed).
Evidence:
- Main measure: t of slope of 2-bar excess return on forecast (choppy calm, forecast > 0): 3.89933; OLS slope t: 3.89933 (threshold: confirm if t >= 2 with the supporting check passing; reject if t <= -2; at least 30 independent cases)
- Supporting check: book mean daily return minus holding on choppy calm coin-days: 0.000918535, passed: True
- Counts: independent cases: 976, choppy calm book days: 1571
- Decided by: The slope's t is 2 or more and the book beats holding on its choppy calm days.
- Reading: Wide day is recomputed from prices as the day's high-low range above the rolling 20-bar mean range including the day (short 1 within long 20), active bars in a window's first 19 rows (no 20-bar history in the record) are left out of the check; cases are grid bars (positions 0,2,4,... per window) with forecast > 0 and regime_trend 'choppy' and regime_agitation 'calm', the coin's mean 2-bar return is taken on the same grid over all its windows, the plan's 'fewer than 30 independent cases' is applied as the minimum count (status 'not observable'), and the book's daily return on a choppy calm coin-day is total_portfolio_value[t+1] / postRebalance_total_value[t] - 1 against close[t+1]/close[t] - 1 for holding.
- Size: unusual move +0.34 % (t 1.13, the cases of one day together: 607 days) per case over 2 bars, 0.045 of the coin's usual move (6.77 %); normal drift in its direction +0.19 %, total +0.54 %; 1119 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d`
Measure: `measure.py`
