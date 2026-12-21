---
plan: 133-03.b2_small-trade-sell-off-rebounds_1d
idea: 133-03.b2_small-trade-sell-off-rebounds
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 2-bar move (long): 0.0092731; day-clustered t: 3.16333 (threshold: positive with day-clustered t >= 2 to confirm; negative with t <= -2 to reject)
- Supporting check: Welch t, upper minus lower half by median forecast: None, passed: False
- Counts: cases: 1685, distinct days: 924
- Decided by: Main measure meets the confirm rule but the supporting check fails, which the plan calls inconclusive.
- Reading: Situation: raw component > 0 on a falling close, trade count above its prior 30-bar mean and average trade size (volume/trade_count) below either its prior 30-bar mean or prior 30-bar volume/count ratio, each gate checked only where computable inside the window, long side = forecast > 0; a case is the first bet (forecast rise of >= 2 points from its lowest positive level since the last bet, from 0 after flat) in each cell of the window's 2-bar grid, its return taken from that bet bar's close over 2 bars within the window; drift = coin's mean 2-bar return on the grid over all windows; day-clustered t uses deviations summed per UTC date with a G/(G-1) correction; median split puts forecast > median in the upper half and <= median in the lower half; the plan's minimum counts give 'not observable'.
- Size: unusual move +0.93 % (t 3.17, the cases of one day together: 924 days) per case over 2 bars, 0.113 of the coin's usual move (7.74 %); normal drift in its direction +0.23 %, total +1.16 %; 1685 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.163 (not below 1), 1685 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-03.b2_small-trade-sell-off-rebounds_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-03.b2_small-trade-sell-off-rebounds_1d`
Measure: `measure.py`
