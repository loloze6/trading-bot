---
idea: 109-03_chop-thin-volume-overhead-rises
brief: 109_choppy-agitated-month-high-hold-rises
data-instruments: LTC, ALGO, ZEC, AAVE, GRT, DOGE, XRP, ATOM, TRX, INJ, ETH, XMR
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: 5637d829b3a4
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated market, with a small share of the past 30 days' volume traded on days that closed above today's close -> replaced: the regime is kept by step 3's code, but no component computes the volume share above today's close (CloseRankInWindowComponent counts those closes without volume, VwapBelowProximityComponent uses distance to the VWAP).
- Comparison: the smaller that share, the more the rise -> adapted: graded, with the position growing as the share shrinks.
- Outcome: the coin rises over the next 5 days -> kept: 5 bars on daily bars, long only.
- Verdict transfer: no: a proxy without volume weighting, or based on VWAP distance, measures a different quantity, so neither its confirmation nor its rejection would carry over to the idea.
Reason: The idea needs, for each bar, the share of the last 30 days' volume traded on days whose close was above today's close. That uses only the coin's own close and volume, and a regime plus a graded forecast could hold it. No catalogue component computes it, and the config cannot multiply or condition one component on another to build it from closes and volumes. UpDayVolumeShareComponent compares each day with the day before, not with today's close. CloseRankInWindowComponent ignores volume. VwapBelowProximityComponent measures distance to an average, not a volume share.
