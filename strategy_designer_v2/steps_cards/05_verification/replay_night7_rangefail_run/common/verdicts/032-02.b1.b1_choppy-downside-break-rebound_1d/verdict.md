---
plan: 032-02.b1.b1_choppy-downside-break-rebound_1d
idea: 032-02.b1.b1_choppy-downside-break-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (471 of 471; 90 % needed).
Evidence:
- Main measure: mean excess next-day return on mean_reversion bars in the choppy profile (cases summed per day): 0.0208343; t of the mean (per-day sums): 1.62348 (threshold: confirm: mean > 0 with t >= 2 on >= 30 days and depth slope > 0; reject: mean < 0 with t <= -2 on >= 30 days)
- Supporting check: slope of next-day excess return on depth below the prior 20-day low: 0.00400633, passed: True
- Counts: days with a case: 217, cases (coin-bars): 469
- Decided by: The t of the mean excess next-day return lies between -2 and 2.
- Reading: Cases are bars with regime 'mean_reversion' and regime_trend 'choppy'; the coin's mean daily return is over all its windows; the depth slope is an OLS of each coin-bar case's next-day excess return on the depth below the prior 20-day low (minus last_history_value, recomputed from prices where unrecorded); the t is the ordinary t of the mean over per-day summed excess returns.
- Size: unusual move +1.30 % (t 1.23, the cases of one day together: 95 days) per case over 1 bars, 0.273 of the coin's usual move (5.21 %); normal drift in its direction +0.12 %, total +1.42 %; 209 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.623 (not below 1), 217 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/032-02.b1.b1_choppy-downside-break-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/032-02.b1.b1_choppy-downside-break-rebound_1d`
Measure: `measure.py`
