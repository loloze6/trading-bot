---
idea: 107-01_up-day-share-continuation
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a coin's share of up closes in its last 20 days -> replaced: the catalogue's only count of up closes, `UpBarShareOfRiseComponent`, reads 0 whenever the 20-day window did not rise, which adds a condition the idea does not have.
- Comparison: a higher share against a lower share -> kept: the share is set against its own past level by `standardise` and a constant offset.
- Outcome: the coin rises more over the next 10 days -> kept: horizon of 10 bars on daily bars, long only.
- Verdict transfer: no: the test would exclude high-share windows that ended with a net fall, so a confirm or a reject would cover only part of the idea's cases.
Reason: The idea needs the plain share of up closes over 20 bars, which comes from a coin's own closes. The only catalogue component that counts up closes is gated on a net 20-bar rise. The other candidates measure something else: `UpDayVolumeShareComponent` weights by volume, `RsiAboveMidlineShareComponent` counts the RSI's side, and `UpCloseStreakLengthComponent` counts only the current run. No combination recovers the ungated count.
