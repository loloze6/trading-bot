---
plan: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d
idea: 103-02.g1.d1.b1.g2_calm-chop-wide-low-close
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1289 of 1289; 90 % needed).
Evidence:
- Main measure: t of slope of 2-bar excess return on forecast (choppy calm, forecast > 0): 3.94923; OLS slope t: 3.94923 (threshold: confirm if t >= 2 with the supporting check passing; reject if t <= -2; at least 30 independent cases)
- Supporting check: book mean daily return minus holding on choppy calm coin-days: 0.000928373, passed: True
- Counts: independent cases: 641, choppy calm book days: 1309
- Decided by: The slope's t is 2 or more and the book beats holding on its choppy calm days.
- Reading: Wide day is recomputed from prices as the day's high-low range above the rolling 20-bar mean range including the day (short 1 within long 20), active bars in a window's first 19 rows (no 20-bar history in the record) are left out of the check; cases are grid bars (positions 0,2,4,... per window) with forecast > 0 and regime_trend 'choppy' and regime_agitation 'calm', the coin's mean 2-bar return is taken on the same grid over all its windows, the plan's 'fewer than 30 independent cases' is applied as the minimum count (status 'not observable'), and the book's daily return on a choppy calm coin-day is total_portfolio_value[t+1] / postRebalance_total_value[t] - 1 against close[t+1]/close[t] - 1 for holding.
- Size: unusual move +0.32 % (t 0.92, the cases of one day together: 466 days) per case over 2 bars, 0.038 of the coin's usual move (6.76 %); normal drift in its direction +0.19 %, total +0.51 %; 746 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +3.054 on the check half (2022 onward) against +3.949 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.b1.g2_calm-chop-wide-low-close_1d`
Measure: `measure.py`
