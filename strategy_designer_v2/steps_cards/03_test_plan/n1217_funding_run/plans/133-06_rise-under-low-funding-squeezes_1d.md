---
idea: 133-06_rise-under-low-funding-squeezes
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin rose over the last day while its funding sits below its 90-day average -> replaced: the rise fits a regime rule, but "funding below its own 90-day average" cannot be a regime condition, since no component outputs funding against its average.
- Comparison: today's funding against its own 90-day average, the gap grading the position -> replaced: the closest available form is the difference of two separately standardised funding readings (1-day and 90-day), each on its own scale, which is not the gap and is not zero when funding equals its average.
- Outcome: the coin rises further over the next 3 days (long) -> kept: 3 bars on daily bars, long only.
- Verdict transfer: no: a test that holds positions outside "funding below its average", graded by a scale-distorted difference, neither confirms nor rejects the idea.
Reason: The funding feed is in the coin's own data, and the config could hold the idea: a rule that the day's return is positive and the gap is positive, plus a graded long on the gap. But no catalogue component gives funding minus its own 90-day mean. Subtracting two standardised `FundingRateComponent`s gives a different quantity, can go short, and cannot gate the regime.
