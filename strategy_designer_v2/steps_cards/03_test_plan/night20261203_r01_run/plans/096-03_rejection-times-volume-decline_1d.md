---
idea: 096-03_rejection-times-volume-decline
brief: 096_rising-agitated-rejected-new-high
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, a new 20-day high day, graded by upper shadow over the past 20 days' mean range times volume over its 20-day mean -> replaced: no catalogue component gives this product or flags an intraday new 20-day high.
- Comparison: none -> kept
- Outcome: the price falls over the next 3 days, more as the product grows -> kept
- Verdict transfer: no: without the new-high day and the wick-times-volume product, the test would grade a different situation.
Reason: The regime comes from the header. The catalogue has the two factors separately: `UpperWickComponent` (`mean_range`) and `VolumeRatioComponent`. No config step multiplies two components, since the forecast is a weighted mean. No component tests the day's high against the prior 20 days' highs: `BarsSinceHighComponent`, `DistanceFromHighComponent`, `BreakoutInMeanRangesComponent` and `DonchianBreakoutComponent` all read where the close sits, which misses rejected days that close below the old high.
