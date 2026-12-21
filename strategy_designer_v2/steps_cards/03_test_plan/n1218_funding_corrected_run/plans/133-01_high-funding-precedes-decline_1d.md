---
idea: 133-01_high-funding-precedes-decline
brief: 133_crowded-funding-positioning-unwinds
data-instruments: LTC, ALGO, XMR, LDO, FIL, DOGE, NEAR, AVAX, ADA, TRX, ATOM, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 236147623983
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's perpetual funding over the last day, above its own 90-day usual level -> kept: day's funding minus its mean over the prior 90 days, short side only, larger as the gap grows.
- Comparison: its own usual level over the past 90 days, and "worse than usual" for the price -> kept: 90-day mean funding excluding today, and the coin's 5-day return minus its normal drift.
- Outcome: the price falls over the next 5 days, more the further funding is above usual -> kept: short position graded by the gap, judged on the 5-bar return.
- Verdict transfer: yes: the config measures exactly the gap the idea names and bets the fall it predicts over its own horizon.
Forecast: The day's funding is compared with its mean over the 90 days before it, and the gap is taken in basis points with its sign flipped (`FundingRateComponent`, period 1, base_period 90, exclude_current 1, scale "bp"). That number is standardised against its own last 90 values (min 22). It is then clipped at 0 from above. The forecast is negative (short) when today's funding is above its 90-day usual level, and its size grows with the gap, up to -20. It is 0 when funding is at or below its usual level. It is never long, because the idea states only the high-funding side.
Config: 133-01_high-funding-precedes-decline_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the non-overlapping 5-bar grid of each window. For each grid bar, take the coin's 5-bar forward return minus the coin's mean 5-bar return over all its windows (the excess return). Regress that excess return on the bar's forecast, using all grid bars including those at 0. The slope is reported with a t that sums cases by day. The idea predicts a positive slope: the more negative the forecast, the lower the excess return.
- Supporting check: On grid bars with a forecast at or below -10, the mean excess 5-bar return is below 0. This is the coin doing worse than usual when funding is clearly high.
- Confirm: The slope's day-clustered t is at least 2 and the supporting check passes.
- Reject: The slope's day-clustered t is -2 or less, meaning the excess return is higher the higher funding is above usual.
- Inconclusive: A slope t between -2 and 2 is inconclusive. So is a slope t of at least 2 with the check failing. Also inconclusive if there are fewer than 100 grid bars with a forecast below 0, or if those bars fall on fewer than 30 distinct days.
