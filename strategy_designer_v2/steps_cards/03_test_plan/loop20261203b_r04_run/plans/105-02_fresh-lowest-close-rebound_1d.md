---
idea: 105-02_fresh-lowest-close-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: ea0cac3a7894
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market (the regime) -> kept: the regime header, added by step 3's code
- Comparison: the fewer days since the coin's lowest close of the past 30 days -> replaced: no catalogue component counts the bars since a lowest close
- Outcome: a larger rise over the next 5 days, long -> kept: 5 bars on daily bars
- Verdict transfer: no: the grading measure is the idea itself, and the only near substitutes measure something else. They measure the distance from the low (`DistanceFromHighComponent` with `extreme` "low"), or the recency of a new high (`BarsSinceHighComponent`). The brief names distance from the low as a rival explanation.
Reason: The idea grades the position by how many bars have passed since the lowest close of the last 30 bars. That count can be computed from the coin's own closes and would fit the config. No component computes it: `BarsSinceHighComponent` counts only from new closing highs. Every low-side component measures distance, depth or the size of a bounce, not elapsed bars, and no composition turns a distance into a time.
