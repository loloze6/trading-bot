---
idea: 081-03_falling-calm-depth-times-high-close-fade
brief: 081_calm-downtrend-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling calm market, a day closes in the upper half of its own range -> adapted: the falling calm regime comes from the header, and "close location at or above 0.5" becomes a detector rule (CloseLocationInRangeComponent, reference "low").
- Comparison: the strength is the 60-day decline's depth times the close's nearness to the day's high -> replaced: no component or composition gives this product; a weighted sum of the two would be the only option.
- Outcome: the price falls over the next day -> kept: short for 1 bar, with the size following the strength.
- Verdict transfer: no: a sum of the two factors still holds a position when there is no 60-day decline, and it grades differently from the product, so its verdict would not be the idea's.
Reason: The forecast must be the 60-day decline's depth multiplied by the close's place in the day's range, which is zero when either factor is zero. The config can only average components by weight, and no catalogue class gives this product. The nearest, `FallTimesFallComponent`, `CloseLocationTimesVolatilityComponent` and `HighProximityMomentumComponent`, multiply other factors or read a multi-day closing high.
