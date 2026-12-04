---
idea: 105-02_fresh-lowest-close-rebound
brief: 105_falling-agitated-fresh-low-rebound
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, few days since the coin's lowest close of the past 30 days -> adapted: the regime (falling agitated) is added by step 3's code; inside it the position is graded by the recency of the 30-day closing low, but no catalogue component measures that recency.
- Comparison: rises after a recent low against rises long after one -> kept: a position that grows as the low is fresher is set against simply holding the coin.
- Outcome: the coin rises over the next 5 days, more the fresher the low -> kept: long only, horizon 5 daily bars.
- Verdict transfer: no: nothing in the catalogue measures the low's recency, and the brief explicitly rejects the depth of the fall or the bounce as substitutes.
Reason: The idea grades the position by the number of days since the lowest close of the past 30 days. No catalogue component computes the age of a window's lowest close. `BarsSinceHighComponent` counts only from new highs. The nearby measures (`DistanceFromHighComponent` with `extreme` "low", `LowProximityScaledRiseComponent`, `DownStreakLossInUsualMovesComponent`) measure price distance from the low or streak length, which the brief names as different, rejected explanations. No combination of components gives a bar count to the minimum close.
