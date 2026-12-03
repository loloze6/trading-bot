---
idea: 098-01_big-rise-high-close-giveback
brief: 098_rising-calm-strong-close-giveback
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, a day's rise large against its 30-day usual move, closing near its high -> replaced: no catalogue component multiplies the day's scaled rise by its close location, and a weighted sum would also short down days that close near their high.
- Comparison: the larger the scaled rise and the nearer the close to the high, the larger the fall -> kept: graded by the product's size.
- Outcome: the price falls over the next two days -> kept: short, held 2 bars on daily bars.
- Verdict transfer: no: a test built on a sum or on one feature alone measures a different situation, so its verdict would not be the idea's.
Reason: The idea's situation is the product of two features: the day's rise in usual 30-day moves, clipped at 0, and the close's location in the day's range. The config cannot multiply two components. A weighted sum of `VolatilityScaledReturnComponent` and `CloseLocationInRangeComponent` would be positive on falling days that close high, and the nearest classes measure something else. `FallCloseLocationComponent` is the fall-side mirror. `VolatilityScaledDistanceFromHighComponent` (`extreme` "low") gives the close's height above the low, not the rise. `ScaledFallRangeMultipleComponent` (`side` "up") weights the rise by the range, not the close location.
