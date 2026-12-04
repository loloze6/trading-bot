---
idea: 107-02_retest-volume-below-average-rebound
brief: 107_choppy-agitated-light-volume-retest
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated coin returns to the area of its past 30 days' heavy-volume low, without closing well below it -> replaced: no component finds the low made on heavy volume; the catalogue only gives the plain 30-day low.
- Comparison: the retest day's volume against the coin's 20-day average daily volume, lighter meaning stronger -> kept: VolumeRatioComponent (period 20, log, negated) measures it.
- Outcome: the price rises over the next 5 days -> kept: horizon 5 bars on daily bars, long only.
- Verdict transfer: no: a test on any 30-day low would neither confirm nor reject a claim about retests of a heavy-volume low.
Reason: The idea needs the past 30 days' low that was made on heavy volume, and how near today's close sits to it. That can be computed from the coin's own high, low, close and volume, and a regime rule could hold it. No catalogue component computes it, alone or combined. DistanceFromHighComponent (extreme "low"), SwingLowTouchNearnessComponent, SwingHighClusterCountComponent (pivot "low") and ReclaimedPriorLowPierceDepthComponent find lows, but none reads the volume on the low's bar. The volume components do not locate the low.
