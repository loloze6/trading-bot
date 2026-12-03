---
idea: 097-03_rise-times-close-height-fade
brief: 097_choppy-calm-strong-close-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: an up day whose rise, in 30-day average daily ranges, is multiplied by the close's height in the day's range -> replaced: no catalogue component, alone or combined, gives this product.
- Comparison: other days, beyond the choppy calm regime's own drift -> kept: judged against holding the coin on the regime's days.
- Outcome: the price falls over the next 2 days, more for a larger product -> kept: a short position held 2 bars on daily bars.
- Verdict transfer: no: the closest config would test the rise alone, or the sum of rise and close height, not their product.
Reason: The idea's strength is a product: the day's rise in 30-day mean daily ranges times where the close sits in the day's range. Configs can only add components by weighted mean, never multiply them. The catalogue has the falling-day mirror (`FallCloseLocationComponent`, "mean_bar_range") and each factor alone (`BreakoutInMeanRangesComponent` period 1 source "close"; `CloseLocationInRangeComponent` "low"), but no rising-day product. Everything needed is in the coin's own daily bars, and with that component the config could hold it, negated and standardised, inside the choppy calm regime.
