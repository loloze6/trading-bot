---
idea: 133-01_high-funding-precedes-decline
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 39ca1b5c0c6c
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's perpetual funding over the last day -> kept: `FundingRateComponent` with `period` 1 on 1d bars is the day's funding.
- Comparison: how far that funding sits above its own usual level over the past 90 days -> replaced: no component gives funding minus its 90-day mean. The closest build, today's funding minus its 90-day mean, scales each term by a different past size, so its sign can be wrong.
- Outcome: the further above usual, the more the price falls over the next 5 days -> kept: a graded short, held 5 bars.
- Verdict transfer: no: the composition can call funding above its 90-day mean "below usual" when funding flips sign, so its verdict is not the idea's.
Reason: The idea needs the day's funding against its own 90-day mean. That is in the coin's `funding_rate` feed and fits the config's logic, but no component centres funding on its past mean. `standardise` cannot be paired with `zscore`, and differencing two standardised funding components divides each by a different past size, which can reverse the sign.
