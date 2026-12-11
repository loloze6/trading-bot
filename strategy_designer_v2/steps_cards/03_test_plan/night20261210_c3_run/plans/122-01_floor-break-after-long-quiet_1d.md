---
idea: 122-01_floor-break-after-long-quiet
brief: 122_calm-uptrend-floor-break-slides
data-instruments: BTC, ADA, XMR, LDO, GRT, DOGE, NEAR, INJ, BCH, ETH, TRX, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a daily close below the lowest low of the prior 20 days, in a rising calm market, stronger the longer since the last such break -> replaced: the break can be a regime rule (`DistanceFromHighComponent`, `extreme` "low", `source` "high", `exclude_current` 1, below 0), but no component counts the bars since the previous break, so the grading would have to use another quantity.
- Comparison: a larger fall than on other calm rising days, and larger the longer the quiet before the break -> kept: the book is flat on other rising calm days, it is judged against holding the coin, and the dose test is the forecast's size.
- Outcome: the coin falls over the next 5 days -> kept: a short held 5 bars on daily bars.
- Verdict transfer: no: a forecast graded by the depth of the break, or by any other available quantity, tests a size the brief says does not matter, so neither a confirm nor a reject would say whether a longer quiet rise gives a larger fall.
Reason: The idea's strength is how long the coin went without closing below its prior 20-day low, and no catalogue component or combination of components counts that (`BarsSinceLowComponent` dates the window's lowest low, which is the break day itself, and the age components track SMA or volatility sides). Everything needed is in the coin's own closes and lows, and the config could hold it: a regime rule for the break and a graded age component inside it.
