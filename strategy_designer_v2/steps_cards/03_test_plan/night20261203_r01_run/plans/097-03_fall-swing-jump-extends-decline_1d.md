---
idea: 097-03_fall-swing-jump-extends-decline
brief: 097_rising-agitated-sharp-drop-extends
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 96a8bca727d3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, a coin has fallen over the past 3 days -> kept: the regime comes from the header, and a detector rule holds the book only while the 3-day return is below 0.
- Comparison: the 5-day swing grown against the 20-day swing -> adapted: the ratio of the 5-day to the 20-day standard deviation of daily returns, minus 1, grades the short size.
- Outcome: the coin falls further over the next 10 days, more the larger the swing growth -> kept: a short book held for 10 daily bars.
- Verdict transfer: yes: the situation and horizon are kept and only the strength is graded, so a confirm or a reject here is a confirm or a reject of the idea.
Forecast: The forecast is computed only on bars where the coin's 3-day return is below 0, inside the rising, agitated regime. Elsewhere it is 0. On those bars it uses `RecentToPriorVolatilityRatioComponent` with `vol_period` 5, `base_period` 20, `base_lag` 0 and `form` "centred". This is the standard deviation of the last 5 daily returns over that of the last 20, minus 1. It is standardised over its past 60 values, negated, and clipped at 0. The forecast is short when the 5-day swing exceeds the 20-day swing, and the short grows with that excess. It is 0 when the swing has not grown. It is never long.
Config: 097-03_fall-swing-jump-extends-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The cases are bars on each window's non-overlapping 10-bar grid where the forecast is below 0. For each case, take the coin's 10-day return from that close minus the coin's mean 10-day return over all its windows (holding), and flip its sign so a fall counts as a gain. The measure is the mean of these values, with t computed with cases on the same day summed together.
- Supporting check: Split the cases at the median of |forecast|. The mean short-direction excess return of the upper half minus that of the lower half must be above 0.
- Confirm: The idea is confirmed when the mean short-direction excess return has t >= 2 over at least 30 cases and the supporting check is above 0.
- Reject: The idea is rejected when the mean short-direction excess return has t <= -2 over at least 30 cases, meaning the coin rebounds against the short beyond its drift.
- Inconclusive: Any t between -2 and 2 is inconclusive. A t >= 2 with the check at or below 0 is also inconclusive. Fewer than 30 cases is inconclusive whatever the t.
