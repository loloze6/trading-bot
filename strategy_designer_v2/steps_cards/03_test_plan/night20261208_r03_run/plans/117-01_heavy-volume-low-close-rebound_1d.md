---
idea: 117-01_heavy-volume-low-close-rebound
brief: 117_heavy-volume-low-close-down-day-rebound
data-instruments: BCH, ATOM, XMR, CRV, FIL, DOGE, AVAX, ETH, ADA, TRX, GRT, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 7652453bfdb3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down close, with the close near the day's low and volume heavy against its usual daily level -> kept: the down close is a regime rule (one-day return below 0); inside it the close's nearness to the low times volume over its prior 20-day mean is graded.
- Comparison: volume against the coin's usual daily level -> kept: the bar's volume over the mean of the 20 prior days' volume.
- Outcome: the coin rises over the next day, more for a lower close and heavier volume -> kept: the position is held 1 bar and sized by that product.
- Verdict transfer: yes: the config measures the idea's down-day situation, its two graded signs and its next-day rise exactly as stated.
Forecast: The forecast is zero on any day the coin does not close below the prior close; the regime detector checks the one-day return and sends those bars to a flat regime. On a down day the forecast is VolumeWeightedCloseLocationComponent with volume_period 20, exclude_current 1 and reference "high". That value is (high − close) / (high − low) × volume / mean of the prior 20 days' volume. It is 0 with the close at the day's high and grows as the close nears the low and as volume rises above its usual level. The two signs multiply, so each adds to the other. It is then standardised over its past 60 values, so an average reading is about +10. It is never negative, so the book is long-only. It grows continuously with both signs.
Config: 117-01_heavy-volume-low-close-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Criterion:
- Horizon: 1 bar
- Main measure: Cases are the down-day bars where the forecast is above 0. For each case, the excess next-day return is close[t+1]/close[t] − 1 minus the coin's mean daily return over all its windows. The measure is the slope of that excess return regressed on the forecast, pooled over coins and windows. Its t uses standard errors clustered by day.
- Supporting check: The mean excess next-day return of the cases in the top fifth of forecast values is above 0.
- Confirm: The slope's t is 2 or more, and the top-fifth mean excess return is above 0.
- Reject: The slope's t is −2 or less.
- Inconclusive: A slope t between −2 and 2, or a slope t of 2 or more with a top-fifth mean at or below 0, is inconclusive. At least 300 down-day cases are needed, with at least 60 in the top fifth; with fewer, the result is inconclusive.
