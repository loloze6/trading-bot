---
idea: 102-01_lower-shadow-length-rebound
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy agitated market, a day with a long lower shadow (low up to the lower of open and close) -> adapted: the regime header keeps the market state; "long" is graded by shadow length, but no component measures this shadow in mean daily ranges.
- Comparison: shadow length against the coin's average daily range over the past 20 days -> replaced: the catalogue gives the lower wick only as a share of the day's range or a percent of the close; `standardise` would set it against past wicks, not past ranges.
- Outcome: a rise over the next 3 days, larger with the longer shadow -> kept: a 3-bar horizon, long only, graded by the shadow's size.
- Verdict transfer: no: the test would measure the shadow against the day's own range, the price or past shadows, not the 20-day mean range the idea names.
Reason: Everything the idea needs is in one coin's own bars: open, high, low and close. The weighted mean cannot multiply or divide two components, so no catalogue component, alone or combined, gives (min(open, close) − low) over the mean of (high − low) across the past 20 days. `LowerWickComponent` offers only "range" and "close". `BreakoutInMeanRangesComponent` (`extreme` "low") measures close − low, which on up days also counts the body.
