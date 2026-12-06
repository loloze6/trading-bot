---
idea: 107-03_unusual-up-day-share-rise
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's share of up closes over its last 20 days, in a rising, calm market -> replaced: no catalogue component counts up closes without a gate; `UpBarShareOfRiseComponent` reads 0 whenever its window did not net-rise.
- Comparison: that 20-day share against the coin's own share over the past 90 days -> replaced: the same gated share at 90 bars, which is 0 when the 90-day window did not rise.
- Outcome: the coin rises more over the next 10 days, the larger the excess -> kept
- Verdict transfer: no: the gated share zeroes stretches the idea counts, so a result would be about rising windows, not about the share of up days.
Reason: The idea needs the plain share of up closes over 20 and 90 bars, computed from the coin's own closes. The config could hold it as a graded forecast inside the brief's regime. No catalogue component computes it: `UpBarShareOfRiseComponent` is gated on a net rise, `UpDayVolumeShareComponent` and `DownDayVolumeShareComponent` weight by volume, and `RsiAboveMidlineShareComponent` counts RSI sides. No weighted combination of these recovers a count of up closes.
