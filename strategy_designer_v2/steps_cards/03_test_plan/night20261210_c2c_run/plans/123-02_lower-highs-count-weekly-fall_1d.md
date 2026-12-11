---
idea: 123-02_lower-highs-count-weekly-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling agitated market, many of the last 10 days with a daily high below the previous day's high -> replaced: no catalogue component counts lower highs, and none of the high-based components can be combined into that count.
- Comparison: a higher count against a lower count of lower highs -> kept: the count itself would grade the forecast.
- Outcome: a larger fall over the next 7 days (short) -> kept: a short position held for 7 bars.
- Verdict transfer: no: without a count of lower highs, the test would measure some other quantity, not the idea.
Reason: The idea needs, on each bar, the number of the last 10 days whose high was below the prior day's high. This is computable from the coin's own highs, but no component outputs it. `HighAbovePriorHighComponent` with `period` 1 gives only one day's comparison and has no lag. Averaging it cannot form a count, and the close-based streak and share components read closes, not highs.
