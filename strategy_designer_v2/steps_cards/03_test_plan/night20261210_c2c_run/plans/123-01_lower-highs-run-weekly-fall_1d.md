---
idea: 123-01_lower-highs-run-weekly-fall
brief: 123_lower-highs-spread-the-decline
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a run of consecutive days whose daily high is below the prior day's high, in a falling, agitated market -> replaced: no catalogue component counts runs of lower highs; the closest, `UpCloseStreakLengthComponent` with `side` "down", counts lower closes instead.
- Comparison: longer runs against shorter ones, and against other days of the same market -> kept: the forecast is graded by run length and judged inside the regime.
- Outcome: a larger fall over the next 7 days -> kept: a short forecast held 7 bars.
- Verdict transfer: no: a test built on runs of lower closes measures a different situation, so neither its confirm nor its reject would speak for runs of lower highs.
Reason: The idea needs the length of the current run of daily highs each below the day before, which can be computed from the coin's own `high` column. No catalogue component outputs it, and no combination of components can count a consecutive run of a condition on highs.
