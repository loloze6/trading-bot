---
idea: 122-01_young-deep-fall-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market; the coin's current leg down from its most recent closing high, deeper in 30-day return std and fewer days old -> replaced: no component, alone or combined, measures the depth weighted by the leg's age (only an additive mix is possible, and it would go long at fresh highs, where there is no leg).
- Comparison: none (graded: the deeper and younger, the larger the rise) -> kept
- Outcome: the coin rises over the next 5 days -> kept
- Verdict transfer: no: without the joint depth-and-age reading, the test would measure plain depth or plain recency, not a young deep leg.
Reason: The leg's depth in usual daily swings exists (`VolatilityScaledDistanceFromHighComponent`), but its age exists only as `BarsSinceHighComponent`. That is a regime measure that jumps and cannot be a forecast source. The config can only add components, not multiply them, so "deeper and younger" cannot be built as one graded reading. An additive mix gives the youngest reading on the day of a new high with zero depth, which is not a leg down.
