---
idea: 133-03_thinner-hours-larger-reversal
brief: 133_quiet-hours-moves-reverse-in-session
data-instruments: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX
data-bar: 1h
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's move over the past four hours -> kept: a 4-bar return, for example `PriceEvolutionOnPeriodComponent` with period 4.
- Comparison: the habitual volume of those four hours against the coin's habitual volume across the whole day, for a move of a given size -> replaced: the catalogue only offers actual recent volume against nearby bars (`ThinVolumeScaledReturnComponent`, `VolumeRatioComponent`), or one bar against the same hour on earlier days (`SameWeekdayVolumeRatioComponent`). None of these is the habitual time-of-day share of those four hours, and the config cannot multiply it by the move.
- Outcome: an opposite move over the next eight hours, larger the quieter the hours -> kept: a short holding period of 8 bars against the move.
- Verdict transfer: no: built on actual instead of habitual volume, the test would judge thin-trading reversal, not the time-of-day effect the idea claims.
Reason: All the data is in the coin's own bars, since volume and timestamps give the habitual hourly volume profile. But no component computes the habitual volume of the last four clock hours relative to the habitual daily volume. The config also cannot multiply such a weight by the 4-hour move, because components are only averaged.
