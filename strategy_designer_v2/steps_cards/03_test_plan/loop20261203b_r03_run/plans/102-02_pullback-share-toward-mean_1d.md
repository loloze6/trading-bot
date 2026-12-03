---
idea: 102-02_pullback-share-toward-mean
brief: 102_rising-agitated-average-pullback-bounce
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the share of the gap between the 20-day high and the 200-day mean that the close has given back -> replaced: no catalogue component, alone or combined, computes this ratio.
- Comparison: none
- Outcome: the coin rises more over the next 5 days -> kept
- Verdict transfer: no: no buildable forecast measures the given-back share, so the result would not bear on the idea.
Reason: The idea's measure is a ratio, (20-day high − close) / (20-day high − 200-day SMA). The catalogue has each distance alone (`DistanceFromHighComponent`, `MovingAverageDistanceComponent`), but a config only takes weighted sums of components and cannot divide one by another. `LowToAverageClosedShareComponent` is the mirror ratio, measured from a recent low up to the average, so it does not measure a pullback from the high down toward the average.
