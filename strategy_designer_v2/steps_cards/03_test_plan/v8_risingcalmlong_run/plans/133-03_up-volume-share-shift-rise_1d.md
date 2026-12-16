---
idea: 133-03_up-volume-share-shift-rise
brief: 133_rising-calm-down-volume-distribution
data-instruments: XRP, ATOM, ZEC, CRV, FIL, DOGE, ETH, BTC, BCH, AVAX, LDO, INJ
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a rising calm market -> kept: the brief's regime, `rising calm`, which step 3's code adds as the regime.
- Comparison: the up-day volume share of the last 10 days against the 20 days before -> replaced: the only composition is the 10-day share minus the 30-day share, which is signed and cannot be kept long-only.
- Outcome: the price rises over the next 5 days, more as the share grew more -> kept: a long position held 5 bars, graded by the growth.
- Verdict transfer: no: the brief is long only, but the composed difference goes short whenever the share fell, which bets on falls the idea does not claim.
Reason: `UpDayVolumeShareComponent` gives the up-day volume share over a single window. A difference of two shares can be built only with weights +1 and -1. That difference is signed, and no step keeps it at zero or above: a `clip` acts on one component, not on the combined forecast. The detector also cannot compare two components to gate the sign. So the growth of the share from the prior 20 days to the last 10, kept long-only, needs a component of its own.
