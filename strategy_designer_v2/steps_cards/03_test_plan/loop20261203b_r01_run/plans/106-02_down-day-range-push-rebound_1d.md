---
idea: 106-02_down-day-range-push-rebound
brief: 106_choppy-agitated-down-day-range-floor-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a choppy, agitated market, its fall from the previous close measured against the 20-day high-to-low range -> replaced: no component or composition gives that fall divided by the 20-day range; the nearest measure the fall in usual moves or against mean bar ranges.
- Comparison: the larger that fall against the range, the larger the rise -> kept: the forecast would be graded by the fall-to-range ratio on down days, and 0 on other days.
- Outcome: the coin rises over the next 3 days -> kept: a 3-bar horizon on daily bars, long only.
- Verdict transfer: no: a test on the fall in usual moves or in mean bar ranges judges a different measure, not the fall against the 20-day range.
Reason: The config can only add weighted components, not divide one by another. No catalogue component divides a one-day fall by the 20-day high-to-low range: `ScaledFallRangeMultipleComponent`, `RiseTimesRangeMultipleComponent` (down), `BreakoutInMeanRangesComponent` and `VolatilityRankedFallComponent` each use a different base, and `vol_normalize` divides by the close's standard deviation, not by the range.
