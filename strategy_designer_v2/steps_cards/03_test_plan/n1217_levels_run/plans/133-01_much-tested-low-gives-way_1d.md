---
idea: 133-01_much-tested-low-gives-way
brief: 133_repeated-tests-wear-out-levels
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: price comes back down to a low it bounced from several times in 90 days -> kept: a regime; the close is falling over 5 days, a confirmed 90-day swing low sits within 2 % of it, and that low's cluster holds at least 3 swing lows.
- Comparison: the more often the low was tested, the larger the fall -> adapted: the short position is graded by the low's swing-low count times the close's nearness to it.
- Outcome: it falls over the next 5 days -> kept: short, held 5 bars.
- Verdict transfer: yes: a short that is larger at more-tested lows, judged on its 5-day forward fall, confirms or rejects the idea as stated.
Forecast: The forecast is non-zero only inside a regime. A bar is in the regime when all three of these hold: - the close is below its close 5 bars earlier; - at least one confirmed swing low of the last 90 bars lies within 2 % of the close (SwingLowTouchNearness above 0); - the nearest swing low under the close belongs to a cluster of at least 3 swing lows within 2 % of it (SwingHighClusterCount, count form, ≥ 3). Inside the regime, the forecast comes from one component: the same cluster measured in its proximity form, N × 1/(1 + D). Here N is the number of swing lows at the level and D is the close's distance above the level in percent. That value is standardised against its own past 90 values and negated. The forecast is therefore always short. It grows with the number of tests and as the close nears the level. Outside the regime it is 0.
Config: 133-01_much-tested-low-gives-way_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Cases are rises of the short forecast of at least the band, one per 5-bar grid cell. For each case, take the coin's 5-bar return from the signal's close, minus the coin's normal 5-bar drift, signed short (the unusual move). The measure is its mean, with its t computed with same-day cases summed.
- Supporting check: Split the cases at the median raw value of tested_low. The mean unusual move of the upper half minus that of the lower half must be above 0.
- Confirm: The mean unusual move is positive (the coin fell more than its drift) with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is negative (the coin rose more than its drift after tested lows) with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. A t ≥ 2 whose supporting check fails is also inconclusive. Fewer than 30 cases across all coins and windows is inconclusive.
