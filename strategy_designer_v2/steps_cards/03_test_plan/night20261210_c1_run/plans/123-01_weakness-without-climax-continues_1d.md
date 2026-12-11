---
idea: 123-01_weakness-without-climax-continues
brief: 123_falling-market-weakness-until-climax
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a larger 20-day drop -> kept: the falling regime comes from the header, and the drop is the negated 20-day return clipped at 0.
- Comparison: effect stronger the smaller the biggest selling day of the past 20 days (volume over 90-day mean × range over 90-day mean) -> replaced: no component computes this daily product or its 20-day maximum, nor scales the drop by it.
- Outcome: a larger further fall over the next 10 days (short) -> kept: a short held 10 bars.
- Verdict transfer: no: without the climax measure, the test would score the plain 20-day drop, not the drop moderated by the absence of a climax.
Reason: The idea needs each day's volume multiple times its range multiple (both against 90-day means), the largest of these over the past 20 days, and the 20-day drop scaled down as that largest day grows. All of it comes from the coin's own bars, but the catalogue has none of it. `LargestVolumeRatioInWindowComponent` covers volume only, no component takes a windowed maximum of range multiples, and the config can only add components, not multiply them.
