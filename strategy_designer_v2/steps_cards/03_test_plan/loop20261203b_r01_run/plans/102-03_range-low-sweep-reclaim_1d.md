---
idea: 102-03_range-low-sweep-reclaim
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, the day's low breaks below the prior 20-day lowest low and the close comes back above it -> kept: the header's regime, plus `ReclaimedPriorLowPierceDepthComponent` (period 20), which is 0 outside the pierce-and-reclaim.
- Comparison: the depth of the break against the coin's average daily range over the past 20 days -> replaced: no catalogue component gives that depth in mean bar ranges; the nearest is the depth in percent of the prior low.
- Outcome: a rise over the next 3 days, larger the deeper the break -> kept: a long position held for 3 bars, sized by the depth.
- Verdict transfer: no: a test of the depth in percent of the prior low would not show whether the depth counted in usual daily ranges sets the size of the rebound, which is the idea's own claim.
Reason: The idea sizes the position by how deep the low pierced the prior 20-day low, counted in the coin's mean daily range, and only on days that close back above that low. No component computes this. `ReclaimedPriorLowPierceDepthComponent` gives the depth in percent. `BreakoutInMeanRangesComponent` measures from the close, not the low. The config has no operation that divides one component by another; `vol_normalize` divides by the 24-bar standard deviation of closes, which is a different quantity.
