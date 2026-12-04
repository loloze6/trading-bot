---
idea: 102-02_days-since-lowest-close-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling agitated market, days since the close was last its 30-day lowest close -> replaced: no catalogue component counts bars since a new closing low (only `BarsSinceHighComponent` does, and only for highs).
- Comparison: none -> kept
- Outcome: price rises over the next 5 days -> kept
- Verdict transfer: no: without a time-since-low measure, any stand-in (a distance from the low, the range position) measures what the brief says must not explain the effect.
Reason: The idea's grading quantity, the number of daily bars since the close was last the lowest of its past 30 closes, comes from the coin's own closes. The config could hold it as a graded long forecast inside the falling agitated regime. No component computes it. `BarsSinceHighComponent` exists only for highs and is a decaying, capped regime measure. The distance and position components (`DistanceFromHighComponent` with `extreme` "low", `DonchianBreakoutComponent`, `LowToAverageClosedShareComponent`) measure how far the price sits from its low, not how long ago the low was. The brief explicitly separates the two.
