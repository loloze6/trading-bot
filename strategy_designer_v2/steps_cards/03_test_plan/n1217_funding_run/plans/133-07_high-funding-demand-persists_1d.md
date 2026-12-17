---
idea: 133-07_high-funding-demand-persists
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's average funding rate over the last day -> replaced: on 1d bars the feed holds only the day's last hourly rate, not the day's average.
- Comparison: that average against its own average over the past 90 days -> adapted: the 1-day reading minus the 90-bar mean, as two standardised components with opposite signs.
- Outcome: the price rises more over the next 7 days the larger the gap above usual -> kept: 7 bars, long when funding is above its 90-day mean, graded by the gap.
- Verdict transfer: no: a test on the day's last hourly print measures a different quantity, so neither a confirmation nor a rejection would carry over to the day's average.
Reason: The funding feed is in the coin's own data, and a graded day-minus-90-day gap fits the config. But on daily bars the engine merges the feed as the last hourly rate before the close, and no component averages the hourly rates inside the bar. The idea's "average funding rate over the last day" cannot be computed from the catalogue, alone or in any combination.
