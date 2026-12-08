---
idea: 114-06_jumpy-fall-rebounds
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin has a 28-day loss, more of it from its few largest down days, the rest taking little or recovering -> kept
- Comparison: the share of the 28-day loss from the few largest down days -> kept
- Outcome: the coin wins back part of that loss over the next 14 days, upward -> kept
- Verdict transfer: yes: the forecast is the share itself on falling 28-day windows, held 14 days, and is judged on the next 14 days' rise.
Forecast: The forecast is built from the share of the 28-day net fall carried by the three largest one-day losses (`TopLossesShareOfFallComponent`, period 28, k 3, form share). Above 1, the rest of the window recovered. The share is standardised against its own past 60 values, so a typical share gives about 10. The forecast is long only and grows with the share. It is zero whenever the close is not below its level 28 days earlier: the component is 0 then, and the regime detector also sends those bars to a flat slot. There is no short side, so the forecast is never negative.
Config: 114-06_jumpy-fall-rebounds_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: The cases are the bars at positions 0, 14, 28, ... of each window where the forecast is above 0. For each case, take the coin's 14-bar return from that bar's close minus the coin's mean 14-bar return over all its windows (holding). Average this excess return weighted by the forecast. Its t is computed with each day's cases summed into one value.
- Supporting check: Split the cases at the median forecast among those cases. The mean excess return of the cases above the median, minus that of the cases below it, is positive.
- Confirm: The forecast-weighted mean excess 14-bar return is above 0 with t >= 2, and the supporting check is positive.
- Reject: The forecast-weighted mean excess 14-bar return is below 0 with t <= -2.
- Inconclusive: The test is inconclusive if t lies between -2 and 2. It is also inconclusive if t >= 2 but the high-minus-low difference is not positive. At least 200 cases on at least 100 distinct days are needed; fewer is inconclusive.
