---
plan: 092-02_falling-market-spike-held-continues_1d
idea: 092-02_falling-market-spike-held-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: next-day excess return, held_rise upper half minus lower half (regime bars): 0.00635897; Welch t: 0.857888 (threshold: Welch t >= 2 confirms (with the supporting check), Welch t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean excess next-day return of regime bars with forecast > 0: 0.00392272, passed: True
- Counts: regime cases: 261, upper half: 147, lower half: 114, forecast > 0 regime bars: 249
- Decided by: Welch t between -2 and 2 decides nothing. No effect (common/verdicts.md): t in the idea's direction +0.858 (below 1), 261 cases (30 needed).
- Reading: The situation is recomputed from prices as 60-bar price change below -10 % and yesterday's return at least 2 times the 20-day std of daily returns (window ending yesterday or the day before), falling back to regime 'trending' where a window lacks history; the median and halves are pooled over all coins and windows, upper half = held_rise post_pipeline_value at or above the median.
- Size: unusual move +0.35 % (t 0.68, the cases of one day together: 143 days) per case over 1 bars, 0.068 of the coin's usual move (5.47 %); normal drift in its direction +0.08 %, total +0.43 %; 241 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.858 (below 1), 261 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/092-02_falling-market-spike-held-continues_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/092-02_falling-market-spike-held-continues_1d`
Measure: `measure.py`
