---
idea: 133-03_small-trade-burst-move-reverts
brief: 133_large-trades-persist-crowd-reverts
data-instruments: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: acb2f0ad812d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a one-day move on a day when the trade count jumps above its 30-day norm while the average trade size falls below its norm -> kept: the component is exactly 0 unless both conditions hold, and grows with the count jump times the size drop.
- Comparison: trade count and average trade size each against the coin's own 30-day norm -> kept: the count against its prior 30-day mean, and the size against its 30-day size.
- Outcome: the day's move is partly given back over the next 2 days, more so the larger the jump and the drop -> kept: the position is against the day's move, held 2 bars, and sized by the product.
- Verdict transfer: yes: the forecast is the idea's own situation and direction, so a confirmed or rejected reversal after these days transfers to the idea.
Forecast: One component, SmallTradeBurstScaledReversalComponent (vol_period 30, count_period 30, size_period 30). It multiplies three factors: - minus the day's return, in usual 30-day moves; - the trade count's excess over its prior 30-day mean (count ratio minus 1, clipped at 0); - the average trade size's shortfall below its 30-day size (1 minus the size ratio, clipped at 0). The result is then standardised over its own past 60 values. The forecast is: - positive (long) after a down day and negative (short) after an up day; - exactly 0 unless the trade count is above its norm and the average trade size is below its norm on that day; - larger the bigger the move, the count jump and the size drop. No regime is needed: the component is itself zero outside the situation and continuous at its edges.
Config: 133-03_small-trade-burst-move-reverts_1d_config.json
Criterion:
- Horizon: 2 bars
- Main measure: Cases are bets, read once per cell of a 2-bar grid in each window: a rise of |forecast| of at least 2 points on its side. For each case, the measure is the coin's return from the case bar's close over the next 2 bars, minus the coin's mean 2-bar return over all windows, times the sign of the forecast. The result is the mean of this directed excess return, with its t, where the cases of one day are summed into one observation.
- Supporting check: Over the cases, the correlation between |forecast| and the directed excess return is above 0. This tests "the bigger the jump and the drop, the larger the retracement."
- Confirm: The mean directed excess return is above 0 with t >= 2, and the supporting check passes (correlation > 0).
- Reject: The mean directed excess return is below 0 with t <= -2 (the moves continue rather than reverse).
- Inconclusive: Any t between -2 and 2 is inconclusive. A t >= 2 together with a correlation <= 0 is also inconclusive. The test needs at least 100 cases spread over at least 60 distinct days; with fewer, the result is inconclusive whatever the t.
