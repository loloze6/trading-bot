---
idea: 122-03_fall-speed-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market, current leg down since its most recent closing high -> kept: the header's regime, added by code; the leg's high is read from closes.
- Comparison: drop per day since that high, in units of the 30-day daily swing -> replaced: no component divides the depth below the high by the bars since it.
- Outcome: the coin rises over the next 5 days, the faster the fall the more -> kept: a long held for 5 bars, sized by the speed.
- Verdict transfer: no: graded on depth alone or on a fixed-period return, the test would measure the fall's size, not its speed.
Reason: The idea's strength is the leg's fall speed: its depth below the most recent closing high, divided by the days since that high, divided by the 30-day swing. Two catalogue components come close, but neither gives it. `VolatilityScaledDistanceFromHighComponent` gives the depth in usual moves with no division by the leg's age. `DownStreakLossInUsualMovesComponent` gives a down-streak's total loss, not a per-day rate since the high. A config can only take weighted means of components, so it cannot divide one by another, and no combination yields a speed.
