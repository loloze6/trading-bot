---
plan: 122-03_fall-speed-rebound_1d
idea: 122-03_fall-speed-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2790 of 2790; 90 % needed).
Evidence:
- Main measure: t of the slope of 5-day excess return on forecast (deviations summed per day): 0.957588; day-clustered slope t: 0.957588 (threshold: confirm t >= 2 with top-third mean excess > 0; reject t <= -2; at least 60 distinct days)
- Supporting check: mean excess 5-day return of top-third forecast cases above 0: 0.00548392, passed: True
- Counts: independent cases (distinct days): 200, cases: 538
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.958 (below 1), 200 cases (30 needed).
- Reading: Situation = raw leg_speed value > 0 (a leg below its 90-day closing high, fallback recomputed from closes where unrecorded) with forecast > 0, regime left to the regime columns; cases = grid bars (positions 0,5,10,... per window) with regime_trend 'falling', regime_agitation 'agitated' and forecast > 0 and a full 5-bar return in the window; coin mean = mean of its grid 5-bar returns over all windows; slope t uses a day-clustered sandwich error with G/(G-1) correction; top third = cases with forecast at or above the 2/3 quantile of the cases' forecasts; the plan's 60-distinct-day minimum is applied as 'not observable'.
- Size: unusual move -0.18 % (t -0.22, the cases of one day together: 155 days) per case over 5 bars, -0.008 of the coin's usual move (11.59 %); normal drift in its direction +0.44 %, total +0.26 %; 213 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.958 (below 1), 200 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2b_run/plans/122-03_fall-speed-rebound_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2b_run/backtests/122-03_fall-speed-rebound_1d`
Measure: `measure.py`
