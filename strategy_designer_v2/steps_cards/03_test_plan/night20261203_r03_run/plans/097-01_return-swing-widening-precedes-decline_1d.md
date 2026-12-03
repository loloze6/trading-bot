---
idea: 097-01_return-swing-widening-precedes-decline
brief: 097_rising-calm-swing-widening-decline
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, the coin's 10-day swing has grown against its 90-day swing -> adapted: the market regime is added by code from the header, and the growth is the 10-day over the 90-day standard deviation of daily returns minus 1, graded from 0 at no growth.
- Comparison: the 10-day swing against the 90-day swing, both ending today -> kept
- Outcome: the coin falls over the next 5 days, more the larger the growth -> kept: the book is short for 5 bars, sized by the growth.
- Verdict transfer: yes: the forecast is short exactly when, and as much as, the swing has widened, inside the named regime and over the idea's 5-day horizon.
Forecast: The forecast uses one indicator, `RecentToPriorVolatilityRatioComponent`, with `vol_period` 10, `base_period` 90, `base_lag` 0 and `form` "centred". Its value is the 10-day standard deviation of daily returns divided by the 90-day one, minus 1. It is positive when the swing has widened and negative when it has shrunk. The value is standardised against its past 90 values, so a usual size is about 10. It is then negated and clipped at a maximum of 0, which keeps the book short only. The forecast is 0 while the swing is at or below its 90-day level. It turns negative as the swing widens and grows in size in proportion to the widening, capped at -20. Outside rising calm, the regime added by code keeps the book flat.
Config: 097-01_return-swing-widening-precedes-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The idea's size, measured on bars in rising calm. A case is a short bet: the forecast falls by at least 2 points, read once per 5-bar grid cell. For each case, take the coin's 5-day return minus its normal 5-day drift, in the short direction. The measure is the mean of this unusual move and its t, with the cases of one day taken together.
- Supporting check: Over all non-overlapping 5-bar grid bars in the regime, the excess 5-day return must have a negative Welch t-difference between the half with the larger shorts (forecast below the median of the nonzero forecasts) and the bars at forecast 0, with t ≤ -1.
- Confirm: The unusual move in the short direction is positive with t ≥ 2, and the supporting check passes.
- Reject: The unusual move in the short direction is negative with t ≤ -2: coins whose swing widened rose more than their drift.
- Inconclusive: Any t between -2 and 2, or a confirming main measure whose check fails. At least 30 distinct days with cases are needed; with fewer, the result is inconclusive.
