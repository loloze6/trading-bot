---
idea: 107-03_heavy-flush-low-retest-rebound
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated coin comes back to its past 30 days' low on lighter volume, without closing well below it -> replaced: no component compares today's volume with the volume of the day that made the 30-day low.
- Comparison: the low day's volume against the coin's average daily volume over the 20 days before that day -> replaced: no component reads the volume of the bar that set the window's low.
- Outcome: the price rises over the next 5 days, more the heavier the low day's volume -> kept: 5 bars on daily bars, long only.
- Verdict transfer: no: without the low day's volume, neither the retest condition nor the idea's strength can be measured, so no verdict would speak for the idea.
Reason: The coin's own bars hold everything the idea needs, and the config could hold it. The retest would be a detector condition inside the choppy agitated regime, and the low day's relative volume would be a graded long forecast. But no catalogue component reads the volume of the bar that set the prior 30-day low. `DistanceFromHighComponent` (`extreme` "low") and `ReclaimedPriorLowPierceDepthComponent` locate the low without its volume. `VolumeRatioComponent` reads only the current or a fixed-offset window. `FailedBreakoutVolumeRatioComponent` does this for highs only. No composition of these can index volume at the low's bar.
