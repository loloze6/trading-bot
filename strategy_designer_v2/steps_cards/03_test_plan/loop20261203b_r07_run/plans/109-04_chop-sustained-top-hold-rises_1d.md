---
idea: 109-04_chop-sustained-top-hold-rises
brief: 109_choppy-agitated-month-high-hold-rises
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 5637d829b3a4
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, agitated market, closes sat high in their 30-day closing range on average over the last 5 days -> replaced: no component averages the range position over 5 bars, so only today's position (`DonchianBreakoutComponent`) is available.
- Comparison: higher 5-day average position against lower -> adapted: graded, the higher the average position, the larger the long.
- Outcome: the coin rises over the next 5 days -> kept: 5 bars on daily bars, against holding the coin.
- Verdict transfer: no: a test on today's range position alone would judge a one-bar reading, not the idea's 5-day hold near the month high.
Reason: The idea's situation is the mean over the last 5 bars of where each close sat in its own 30-day closing range. No catalogue component computes it, and the config cannot average a component over past bars: `standardise` must be the only history op in `transforms`, a history op in `history_transforms` sees one value, and `DonchianBreakoutComponent` has no `lag` setting that would let five lagged copies be averaged by weight.
