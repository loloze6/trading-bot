---
idea: 105-01_fresh-low-agitated-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market, few days since the 30-day lowest low -> replaced: no catalogue component counts the days since the 30-day lowest low (only distance or proximity to it, which the brief excludes).
- Comparison: rises soon after the low against rises long after it -> kept: a forecast graded by the low's freshness compares them.
- Outcome: larger rise over the next 5 days -> kept: horizon 5 bars on daily bars, long only.
- Verdict transfer: no: a test built on depth or bounce from the low tests the rival the brief rules out, not the low's recency.
Reason: The idea grades the position by how many days have passed since the coin's lowest low of the past 30 days. That value comes from the coin's own highs and lows, and the config could hold it, but no catalogue component computes it. `BarsSinceHighComponent` counts only from new closing highs. `DistanceFromHighComponent` with `extreme` "low" and the other low-proximity components measure the depth or the bounce from the low, which the brief names as the alternative to be told apart.
