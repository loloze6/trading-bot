---
plan: 032-02.b1_choppy-downside-break-one-day-rebound_1d
idea: 032-02.b1_choppy-downside-break-one-day-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (471 of 471; 90 % needed).
Evidence:
- Main measure: mean next-day unusual move (return minus coin mean daily return) over cases with forecast > 0: 0.00963975; t of the mean, cases of one day together: 1.62873 (threshold: confirm: mean > 0 with t >= 2.0 and slope > 0; reject: mean < 0 with t <= -2.0; at least 30 distinct case days)
- Supporting check: OLS slope of the next-day unusual move on the forecast: 0.00451929, passed: True
- Counts: cases (distinct days): 217, cases (coin-bars): 469
- Decided by: The t lies between -2.0 and 2.0, which the plan rules inconclusive.
- Reading: The situation is read from the raw depth value (< 0), or from prices when it is not recorded; the cases are the bars with forecast > 0 and regime_trend == 'choppy', as the plan's Regime line holds no position outside choppy; the window's last bar is left out, having no next close; the t is day-clustered: the deviations are summed per UTC day, SE = sqrt(G/(G-1) * sum of squared day sums) / n.
- Size: unusual move +1.30 % (t 1.23, the cases of one day together: 95 days) per case over 1 bars, 0.273 of the coin's usual move (5.21 %); normal drift in its direction +0.12 %, total +1.42 %; 209 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.629 (not below 1), 217 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/032-02.b1_choppy-downside-break-one-day-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/032-02.b1_choppy-downside-break-one-day-rebound_1d`
Measure: `measure.py`
