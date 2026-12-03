---
idea: 105-01_fresh-low-agitated-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: ea0cac3a7894
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, fewer days since the 30-day lowest low -> replaced: the catalogue gives only the price distance from the low or the age of a closing high, not the days since the lowest low.
- Comparison: rises after a recent low against rises long after one -> kept: the regime's coin-days are graded by the low's age.
- Outcome: a larger rise over the next 5 days -> kept: 5 bars long.
- Verdict transfer: no: a test graded by price distance from the low measures the depth of the bounce, which the brief names as the rival explanation.
Reason: The idea is graded by the days since the lowest low of the past 30 bars, which is read from the coin's own low column. No component computes it. `BarsSinceHighComponent` counts only from new closing highs, and `negate` cannot turn highs into lows. `DistanceFromHighComponent` (`extreme` "low") and `LowProximityScaledRiseComponent` measure price distance, not time.
