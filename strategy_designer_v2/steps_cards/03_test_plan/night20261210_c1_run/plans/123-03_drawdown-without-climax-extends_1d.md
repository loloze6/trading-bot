---
idea: 123-03_drawdown-without-climax-extends
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 1f915a44dd21
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, the close's depth below its 60-day high -> kept: a falling-trend regime added by code, with the depth below the 60-day closing high graded inside it.
- Comparison: the effect is stronger the smaller the biggest selling day of 20 days (volume over its 90-day mean x range over its 90-day mean range) -> replaced: the only component that discounts depth by this size counts the largest day of any direction, not selling days only.
- Outcome: a larger further fall over the next 20 days -> kept: a short held 20 bars.
- Verdict transfer: no: a big up day, such as a short squeeze, would count as a climax, so the result would not test the selling-climax condition.
Reason: The idea needs the depth below the 60-day closing high, discounted by the largest down-close day's volume-times-range multiple over 20 days. `FallDiscountedByLargestVolumeRangeMultipleComponent` picks its climax from every day, and the config cannot multiply two components to combine the depth with `LargestVolumeTimesRangeRatioInWindowComponent` (`bars` "down"). All the data is in the coin's own bars, so only the component is missing.
