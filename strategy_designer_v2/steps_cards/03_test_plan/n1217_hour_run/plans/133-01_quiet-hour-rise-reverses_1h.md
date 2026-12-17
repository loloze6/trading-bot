---
idea: 133-01_quiet-hour-rise-reverses
brief: 133_quiet-hours-moves-reverse-in-session
data-instruments: LTC, ADA, XMR, CRV, FIL, DOGE, AVAX, ATOM, NEAR, GRT, XRP, TRX
data-bar: 1h
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin rose during its own habitually quietest-volume hours of the day -> replaced: no component finds a coin's own quiet hours, so only a fixed UTC hour block, which is not the idea, could stand in.
- Comparison: none (the idea grades the fall by the size of the quiet-hour rise) -> adapted: the forecast is graded by the size of the quiet-hour rise.
- Outcome: the price falls over the next eight busy hours -> kept: a short position held for 8 bars on 1h bars.
- Verdict transfer: no: a test on fixed UTC hours, or on the last few bars whatever their hour, measures a different situation, so neither a confirm nor a reject would carry over to the idea.
Reason: Each coin's habitually quiet hours can be computed from its own hourly volume by hour of day, and the config could hold them as a regime rule with a graded forecast inside. But no catalogue component, alone or combined, computes a coin's usual volume at a given hour of the day against its overall usual volume, or the return made only over those quiet hours. `SameWeekdayVolumeRatioComponent` with `step` 24 compares this bar's volume with the same hour on past days, not that hour's usual level with the other hours, and `HourOfDayComponent` gives only fixed clock hours shared by every coin.
