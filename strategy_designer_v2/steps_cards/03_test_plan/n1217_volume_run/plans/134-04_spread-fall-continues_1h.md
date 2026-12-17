---
idea: 134-04_spread-fall-continues
brief: 134_intraday-volume-concentration-separates-forced-flow
data-instruments: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 24-hour fall made on volume spread evenly across many of the day's hours -> adapted: a regime holds only while the 24-bar return is below 0 and the top 3 hourly volumes of the last 24 bars carry at most 25 % of the day's volume; inside it, the size is graded by the depth of the fall.
- Comparison: how evenly the day's volume was spread across its hours -> kept: the median over the mean of the last 24 hourly volumes, which nears 1 as the volume spreads evenly; a more even day gives a larger short.
- Outcome: the price keeps falling over the next two days (48 bars) -> kept: short, held 48 bars, judged on the coin's 48-bar return after its normal drift.
- Verdict transfer: yes: the test shorts only evenly spread 24-hour falls, sized by the fall and the evenness, and judges the next 48 bars, which is the idea's own claim.
Forecast: The regime detector holds a position only on bars that meet two conditions: - the 24-bar percent return is below 0; - the share of the 24 bars' volume carried by their 3 largest hours is at most 0.25. An even spread gives 0.125, so 0.25 means the top three hours carry no more than twice their even share. The idea gives no number for "evenly", so this level is a convention. Inside the regime the forecast is the equal-weight mean of two parts: - the 24-bar return, standardised over its last 60 values and clipped at 0. It is negative, and grows more negative the deeper the fall. - the median-over-mean ratio of the last 24 hourly volumes, standardised over its last 60 values and negated. It is negative, about -10 at its usual level, and more negative the more even the day. So the forecast is always short inside the regime, larger with a larger fall and a more even day, and zero outside the regime.
Config: 134-04_spread-fall-continues_1h_config.json
Criterion:
- Horizon: 48 bars
- Main measure: The unusual move, per case. A case is a short bet: a fall of the forecast of at least 2 points, read once per 48-bar grid cell. The unusual move is the coin's 48-bar return from the signal bar's close, minus the coin's mean 48-bar return over all windows, signed in the short direction. The measure is its mean over the cases, with its t computed on cases grouped by day.
- Supporting check: Among the cases, the mean unusual move of the half with the larger |forecast| minus that of the smaller half (Welch t).
- Confirm: The mean unusual move is positive (the price falls more than its drift) with t ≥ 2, and the larger-|forecast| half minus the smaller half is above 0.
- Reject: The mean unusual move is negative (the price rises more than its drift after these falls) with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming main measure whose size check is at or below 0. The test needs at least 100 cases on at least 30 distinct days; with fewer it is inconclusive whatever the t.
