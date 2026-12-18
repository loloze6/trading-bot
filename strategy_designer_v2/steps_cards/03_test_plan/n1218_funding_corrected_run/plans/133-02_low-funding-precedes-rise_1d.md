---
idea: 133-02_low-funding-precedes-rise
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's perpetual funding over the last day -> kept: `FundingRateComponent` with `period` 1 on daily bars is the day's funding.
- Comparison: how far that funding sits below its own usual level over the past 90 days -> replaced: no component subtracts the 90-day mean, and the standardised difference of a 1-day and a 90-day funding component is a different quantity.
- Outcome: the coin's price rises more over the next 5 days, the further below it sits -> kept: 5 bars on daily bars, graded by the size of the gap.
- Verdict transfer: no: each component is divided by its own past mean size, so the two do not cancel when funding equals its usual level, and the forecast's sign can disagree with the idea's comparison.
Reason: The `funding_rate` feed holds everything the idea needs, and a graded forecast could hold the gap. But `standardise` must come first on every component, so a difference of the day's funding and its 90-day mean, each standardised on its own scale, is biased. It does not give "last day's funding minus its own 90-day usual level". No catalogue component computes that deviation.
