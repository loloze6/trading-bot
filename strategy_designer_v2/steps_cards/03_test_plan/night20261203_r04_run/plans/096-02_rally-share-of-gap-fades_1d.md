---
idea: 096-02_rally-share-of-gap-fades
brief: 096_calm-downtrend-average-retest-fades
data-instruments: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, a rally from the coin's 10-day low has closed a share of the gap up to its 200-day mean -> kept: the regime line handles the market, but the share itself has no component.
- Comparison: a larger share of the gap closed against a smaller one -> kept: graded by the share.
- Outcome: the coin falls over the next 5 days, more as the share grows -> kept: a 5-bar short on daily bars.
- Verdict transfer: no: no catalogue component computes the share, and weighted sums of the separate distances cannot form the ratio.
Reason: The idea needs (close − 10-day low) / (200-day mean − 10-day low). The catalogue gives each distance alone: `DistanceFromHighComponent` with `extreme` "low" for the first, and `MovingAverageDistanceComponent` for the second. The config only combines components by weighted sums, so it cannot divide one by the other. No combination yields the share without replacing it.
