---
idea: 133-03_sustained-high-funding-lags-market
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: untestable
catalogue: 075cdd6762cb
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's funding summed over the last 3 days, far above usual -> replaced: on 1d bars the funding feed holds only the day's last hourly rate. The 3-day sum of 72 hourly rates becomes the mean of 3 single-hour samples.
- Comparison: that 3-day sum against its usual 3-day sum over the past 90 days -> replaced: standardise only scales by the past mean of the 3-sample proxy. The difference from the usual sum is not measured.
- Outcome: over the next 7 days the coin's return trails the 25-coin market average -> adapted: the position is in the coin alone over 7 bars, and its return is measured against the market feed's 7-day move.
- Verdict transfer: no: the test would judge three sampled hourly rates, not the funding the longs actually paid over 3 days.
Reason: On daily bars the funding feed gives only the last hourly rate of each day, so no config can read the coin's funding summed over 3 days (72 hourly payments) or its usual 90-day level. That data is not on the bars at this bar size, and no component can reach the hourly rates under it.
