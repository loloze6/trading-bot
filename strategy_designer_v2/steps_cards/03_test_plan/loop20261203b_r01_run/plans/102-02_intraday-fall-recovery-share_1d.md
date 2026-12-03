---
idea: 102-02_intraday-fall-recovery-share
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a day that fell sharply from open to low, and how far the close sits back above that low as a share of the intraday fall -> replaced: no component gives (close − low) / (open − low). The nearest are the close's height above the low in percent, or its share of the whole bar range.
- Comparison: a fuller recovery after the same fall against a close near the low -> replaced: the same missing share is needed to rank recoveries after an equal fall.
- Outcome: the price rises over the next 3 days, more for a fuller recovery -> kept: 3 bars on daily bars, long only.
- Verdict transfer: no: a test on height above the low, or on share of the bar range, mixes in the fall's size or the bar's upper part, so its verdict would not be the idea's.
Reason: The bars hold everything needed: the regime comes from the header, and the sharp open-to-low fall from `OpenToLowDropComponent`. But no component computes the close's recovery as a share of the open-to-low fall. The config cannot divide one component by another. `OpenRiseGivebackShareComponent` is the high-side mirror, and `CloseLocationInRangeComponent` and `LowerWickComponent` divide by the whole bar range.
