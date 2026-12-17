---
idea: 133-02_quiet-hour-fall-rebounds
brief: 133_quiet-hours-moves-reverse-in-session
data-instruments: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX
data-bar: 1h
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a fall during the coin's habitually quietest hours, where its own volume is usually lowest -> replaced: no component finds a coin's own habitually quiet hours; the only option is fixed clock hours.
- Comparison: none; the idea only grades by size: a larger quiet-hour fall gives a larger rebound -> kept: the long position grows with the quiet-hour fall.
- Outcome: price climbs back over the next eight busy hours -> kept: long, horizon 8 bars on 1h bars.
- Verdict transfer: no: with fixed clock hours instead of the coin's own quiet hours, a result would not confirm or reject the idea.
Reason: The situation depends on the coin's own hour-of-day volume profile, taken from its own bars. That means knowing which hours are habitually its quietest, and how much it fell across them. No component computes this. `HourOfDayComponent` gives only the clock hour. `SameWeekdayVolumeRatioComponent` (step 24) compares one hour with its own past, not with the other hours. `VolumeRatioComponent` cannot be divided by another component in a config.
