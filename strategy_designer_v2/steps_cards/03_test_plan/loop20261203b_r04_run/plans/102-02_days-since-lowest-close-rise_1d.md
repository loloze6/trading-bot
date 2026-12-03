---
idea: 102-02_days-since-lowest-close-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, many days since the daily close was last its lowest close of the past 30 days -> replaced: no catalogue component counts bars since a closing low (`BarsSinceHighComponent` counts only highs); the nearest measure, the distance above the 30-day low, is the quantity the brief excludes.
- Comparison: more days since that low against fewer -> kept: it would be a graded forecast that grows with the count.
- Outcome: the price rises over the next 5 days -> kept: a long-only position held 5 bars on daily bars.
- Verdict transfer: no: the stand-in measures distance from the low, not time since it, so its result says nothing about the idea.
Reason: The idea's situation is the number of days since the close last set a new 30-day closing low, and no component or combination computes it. `BarsSinceHighComponent` works only on new highs and falls as time passes. The distance-from-low components measure how far price has climbed, which the brief rules out as the explanation.
