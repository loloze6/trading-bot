---
plan: 061-01.d2_rising-calm-up-day-continuation_1d
idea: 061-01.d2_rising-calm-up-day-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2053 of 2053; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar forward return on forecast (grid bars with forecast > 0, pooled): 0.00147585; OLS slope t, clustered by day: 1.21961 (threshold: slope > 0 with day-clustered t >= 2 (confirm, with supporting check); slope < 0 with t <= -2 (reject); at least 100 grid cases)
- Supporting check: mean excess 5-bar return, upper half of forecasts minus lower half: 0.0205467, passed: True
- Counts: grid cases with a positive forecast: 387, days of the cases: 181, active bars: 2053
- Decided by: The slope has |t| < 2 (inconclusive rule).
- Reading: Situation = raw scaled_rise > 0 on the long side (sign recomputed from the 1-day return where not recorded); coin mean = mean 5-bar return over all grid bars of all its windows; t is an OLS cluster-robust t by UTC day (CR1 correction); halves = cases sorted by forecast (ties by coin, time), lower and upper floor(n/2), middle case dropped when n is odd; no extra regime filter is applied beyond forecast > 0; the plan's '<100 cases' rule is reported as 'not observable'.
- Size: unusual move -0.29 % (t -0.47, the cases of one day together: 403 days) per case over 5 bars, -0.039 of the coin's usual move (11.28 %); normal drift in its direction +0.73 %, total +0.45 %; 759 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.220 (not below 1), 181 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_risingcalm_run/plans/061-01.d2_rising-calm-up-day-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_risingcalm_run/common/backtests/061-01.d2_rising-calm-up-day-continuation_1d`
Measure: `measure.py`
