---
idea: 133-02_low-funding-gap-then-rises
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's funding rate averaged over the last day -> replaced: on 1d bars the funding column holds only the day's last hourly rate, so the day's average cannot be read.
- Comparison: how far that average sits below the coin's own 90-day average funding -> replaced: no component gives a short funding mean minus a long one, and two standardised funding components subtracted are each divided by their own scale, which is not the raw gap.
- Outcome: the price rises over the next 7 days, more the larger the gap -> kept: 7 bars on daily bars, long when funding is below its 90-day level and short when above.
- Verdict transfer: no: a test on the last hourly print, compared with its 90-day mean through two separately scaled components, measures a different quantity from the idea's gap, so its verdict would not carry over to the idea.
Reason: The idea needs the gap between the coin's funding averaged over its last day and its funding averaged over the past 90 days. That data is in the coin's own funding feed, and a graded config could hold it. But on daily bars no catalogue component averages the hourly funding within the bar. No component, and no combination of `FundingRateComponent` instances, gives the short mean minus the long mean in the same units: `standardise` rescales each component by its own past size and does not centre it.
