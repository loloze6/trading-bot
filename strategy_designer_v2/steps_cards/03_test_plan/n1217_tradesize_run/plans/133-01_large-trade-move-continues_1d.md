---
idea: 133-01_large-trade-move-continues
brief: 133_large-trades-persist-crowd-reverts
data-instruments: BCH, DOT, ZEC, LDO, GRT, DOGE, TRX, AVAX, XRP, CRV, NEAR, FIL
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day whose average trade size (volume / trades) is far above its own 30-day norm -> kept: a regime condition, at least twice its norm (the usual convention for a spike, since the idea gives no number); inside it the position is graded by how far above.
- Comparison: the coin's own 30-day average trade size -> kept: `AverageTradeSizeComponent` (`period` 1, `base_period` 30).
- Outcome: that day's move continues in the same direction over the next 5 days, more so the larger the excess -> kept: long after an up day, short after a down day, sized by the excess, held 5 bars.
- Verdict transfer: yes: the test bets exactly on the follow-through of large-trade days, in the move's direction and sized by the excess, so its result is the idea's result.
Forecast: The regime detector reads two values at each daily close: the day's average trade size against its 30-day mean, minus 1 (`AverageTradeSizeComponent`, period 1, base 30), and the day's percent move (`PriceEvolutionOnPeriodComponent`, period 1). - When the excess is 1.0 or more (trades at least twice their usual size) and the day closed up, the bar is `trending`. The forecast is the excess standardised against its own past 60 values. It is positive (long) and grows with the excess. - When the excess is 1.0 or more and the day closed down, the bar is `mean_reversion`. The forecast is the same standardised excess, negated: short, growing with the excess. - On every other bar the forecast is 0 (flat). - Each bet is held for the idea's 5 days.
Config: 133-01_large-trade-move-continues_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Each case is a bet (a rise of the forecast on its side of at least the band), read once per 5-bar grid cell of each window. For each case, take the coin's 5-bar return from the signal bar's close, in the bet's direction, minus the coin's normal 5-bar drift taken in that same direction. The measure is the mean of this over all cases, with its t computed with cases of one day summed together, before costs.
- Supporting check: Across the cases, the slope of that directional 5-bar unusual return on the absolute forecast at the signal bar is above zero.
- Confirm: The main measure's mean is above 0 with t ≥ 2, and the supporting check's slope is above 0.
- Reject: The main measure's mean is below 0 with t ≤ -2: the moves made on large trades reverse instead of continuing.
- Inconclusive: Any other result is inconclusive. This includes: - a t between -2 and 2; - a confirming main measure whose slope is 0 or below; - fewer than 30 distinct days carrying cases, all coins together, whatever the t.
