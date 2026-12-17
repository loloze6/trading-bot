---
idea: 134-02_choppy-calm-below-range-falls
brief: 134_choppy-calm-unforced-slide-continues
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: close slid below the lowest close of the 60 days before the last 20, in a choppy calm market -> replaced: the catalogue only measures distance below a low whose window includes the last 20 days (`DistanceFromHighComponent` extreme "low"), not the low of the 60 days before them.
- Comparison: the old range's lowest close, bars t-80 to t-21 -> replaced: no component reads a window that ends 20 bars before the current close.
- Outcome: the price keeps falling over the next 10 days, more the deeper below -> kept: short, graded by depth, held 10 bars.
- Verdict transfer: no: a test on the inclusive 80-day low fires only at fresh lows and misses closes that sit below the old range but above the recent low, so its verdict is not the idea's.
Reason: All the idea needs is in each coin's own closes, and the config could hold it as a condition plus a graded depth. But no catalogue component computes the close's distance below the lowest close of a window that ends 20 bars before bar t. No composition gives it either: `lag` settings delay the current close too, and differences of components cannot form a minimum over a lagged window.
