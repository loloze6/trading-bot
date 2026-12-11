---
idea: 123-03_drawdown-without-climax-extends
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a deeper close fall below its 60-day high -> kept: the falling regime plus `DistanceFromHighComponent` (60, close, percent), graded by depth.
- Comparison: stronger the smaller the past 20 days' biggest selling day (volume over 90-day mean times range over 90-day mean range) -> replaced: no catalogue component gives that 20-day maximum, or depth scaled by it.
- Outcome: a larger further fall over the next 20 days -> kept: a short held 20 bars, judged against holding the coin.
- Verdict transfer: no: without the climax-size modulation, a test of depth alone cannot confirm or reject the idea's claim that the fall is stronger when no climax has happened.
Reason: The idea needs, from one coin's own bars, the largest daily volume-times-range multiple of the last 20 days, and depth scaled down as that multiple grows. No component computes either. `LargestVolumeRatioInWindowComponent` reads volume only. `FallVolumeVolatilityWeightedComponent` reads one bar and uses return volatility, not range. The config's weighted mean can add components but cannot multiply them.
