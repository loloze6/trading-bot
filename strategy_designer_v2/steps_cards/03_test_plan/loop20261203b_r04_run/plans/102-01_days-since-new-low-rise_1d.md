---
idea: 102-01_days-since-new-low-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, days since the low last set a new 30-day low -> replaced: the catalogue has no count of days since a new low, only the distance from the low, which the brief names as the rival explanation.
- Comparison: more days without a new low against fewer -> kept: a graded forecast that grows with the count would hold it.
- Outcome: the price rises over the next 5 days -> kept: 5 bars on daily bars, long only.
- Verdict transfer: no: a test on the distance from the low would judge the brief's rival explanation, not time without a new low.
Reason: The regime comes from the regime line, and everything else is in each coin's own highs and lows. No catalogue component counts the bars since the last new 30-day low, alone or combined. `BarsSinceHighComponent` covers only closing highs and shrinks with time. `DistanceFromHighComponent` with `extreme` "low" measures distance, not time. The streak and age components count other events.
