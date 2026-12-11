---
idea: 123-02_weakness-far-from-climax-continues
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling market with a larger 20-day drop -> adapted: the falling regime is added by code, and the 20-day fall is graded as the clipped, negated 20-day return.
- Comparison: the effect grows with days since the coin's largest volume-times-range day of the past 60 days, each day's size being volume over its 90-day average times range over its 90-day average -> replaced: no catalogue component gives this day count, and no config step can make the fall's size depend on it. Only a volume-only largest ratio, with no age, exists.
- Outcome: a larger further fall over the next 10 days -> kept: a short held 10 daily bars.
- Verdict transfer: no: without the days-since-climax weighting, the test measures plain weakness continuation in falling markets and not the idea's claim.
Reason: The catalogue has nothing that measures how many days have passed since the 60-day largest volume-times-range day. The config can only add or subtract components, so it cannot make the 20-day fall's forecast grow with that age, which the idea needs. Both quantities come from the coin's own daily bars, so the idea is buildable once these components exist.
