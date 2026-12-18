---
idea: 136-03_light-volume-breakout-failure
brief: 136_breakout-volume-decides-follow-through
data-instruments: LTC, ADA, ZEC, AAVE, GRT, DOGE, DOT, ATOM, BCH, XRP, BTC, INJ
data-bar: 4h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 1a0820ac9efd
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a 4h bar closes above the highest high of the prior 24 hours on volume below its past 5 days' average -> adapted: "after the bar" made "on the bar" (a regime on that bar), and the bet is held 3 bars.
- Comparison: the bar's volume against the coin's average 4h volume of the past 5 days -> kept
- Outcome: the price falls over the next 12 hours, more the lighter the volume -> kept
- Verdict transfer: yes: the regime is exactly the light-volume close above the prior day's high, and the short grows with how light the volume is.
Forecast: The forecast is non-zero only on a bar that is in the regime. That bar must close above the highest high of the 6 prior bars, read as DistanceFromHighComponent (period 6, source "high", exclude_current 1) above 0. Its volume must also be below the mean of the 30 prior bars, read as VolumeRatioComponent (period 30, exclude_current 1) below 1. On every other bar the forecast is 0. Inside the regime, the forecast is VolumeRatioComponent (period 30, exclude_current 1, form "centred"), which is volume / prior 30-bar mean − 1, standardised over 60 bars. Inside the regime that value is always negative, so the forecast is short. It is near 0 when volume is just under its average and grows in size as volume gets lighter, up to −20.
Config: 136-03_light-volume-breakout-failure_4h_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the bets of the short forecast, read once per 3-bar grid cell. For each case, take the coin's 3-bar return from the signal bar's close, minus the coin's normal 3-bar drift over all windows, in the short direction. The measure is the mean of this move, with its t computed with each day's cases pooled into one.
- Supporting check: Across cases, the slope of that short-direction move on the size of the forecast (lighter volume gives a larger size) is above 0.
- Confirm: The mean short-direction move is above 0 with t ≥ 2, and the slope is positive.
- Reject: The mean short-direction move is below 0 with t ≤ −2, meaning light-volume breakouts keep rising beyond drift.
- Inconclusive: Any t between −2 and 2 is inconclusive. So is a confirming mean whose slope is not positive. At least 100 cases are needed across coins and windows, and fewer is inconclusive.
