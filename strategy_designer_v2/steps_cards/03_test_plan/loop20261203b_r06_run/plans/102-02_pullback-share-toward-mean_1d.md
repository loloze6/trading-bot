---
idea: 102-02_pullback-share-toward-mean
brief: 102_rising-agitated-average-pullback-bounce
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, the share of the gap between the coin's 20-day high and its 200-day mean that the close has given back -> replaced: no catalogue component, alone or in a weighted sum, computes this ratio.
- Comparison: a larger given-back share against a smaller one -> kept: graded long position, larger as the share grows.
- Outcome: a larger rise over the next 5 days -> kept: 5 bars on daily bars, long only.
- Verdict transfer: no: without the share itself, a confirm or a reject would be about another quantity, not the idea.
Reason: The idea needs (H20 − close) / (H20 − SMA200), the close's retreat from its 20-day high divided by the high's distance above the 200-day mean. The catalogue has each distance on its own (`DistanceFromHighComponent`, `MovingAverageDistanceComponent`), but the config can only add components with weights, never divide one by another. `LowToAverageClosedShareComponent` measures from a 10-bar low toward the mean, not from a high.
