---
idea: 100-01_scaled-fall-weeks-decline
brief: 100_calm-uptrend-shock-starts-slide
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 87c5186eb602
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a one-day fall, sized against the coin's 30-day usual daily move, in a rising calm market -> adapted: the size of the fall is graded (bigger fall in usual moves, bigger short), the regime is added by code, and the brief's "large" becomes a graded dead zone.
- Comparison: the fall against the 30-day usual daily move -> kept: the day's return is divided by the 30-day standard deviation of daily returns.
- Outcome: the coin declines over the next 20 days, more after larger falls -> kept: the short is held 20 bars, and its size grows with the fall.
- Verdict transfer: yes: the forecast is short only after a fall, in proportion to the fall in usual moves, and is held for 20 days inside the rising calm regime, so a confirmed or rejected decline after such falls confirms or rejects the idea.
Forecast: The forecast uses one component, VolatilityScaledReturnComponent with period 1 and vol_period 30. It reads the day's return divided by the 30-day standard deviation of daily returns. - It is standardised against the mean absolute size of the past 60 values, then clipped at a maximum of 0, so only falls give a forecast. - signed_power with exponent 2 and pivot 10 then damps small falls towards 0 and amplifies large ones. - The forecast is negative (short) on a down day, and its size grows with the square of the fall in usual moves. It is 0 on up and flat days, and it is never positive. - Code adds the regime, so the book is flat outside rising calm. Code also holds each short bet for 20 bars.
Config: 100-01_scaled-fall-weeks-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The cases are the bets: a fall of the forecast of at least 2 points, read once per 20-bar grid cell. For each case, take the coin's 20-bar return from the case bar's close, minus the coin's normal 20-bar drift over all its windows, with the sign flipped to the short side. The measure is the mean of this unusual move and its t, with cases of the same day summed together.
- Supporting check: Across the cases, regress the short-side unusual move on the size of the forecast at the case bar. The slope must be positive with a t of 1 or more: larger falls are followed by larger declines.
- Confirm: The mean short-side unusual move is above 0 with a t of 2 or more, and the supporting slope is positive with a t of 1 or more.
- Reject: The mean short-side unusual move is below 0 with a t of -2 or less (the coin rises more than its drift after such falls), or the slope is negative with a t of -2 or less.
- Inconclusive: Anything else is inconclusive, including a t between -2 and 2 and a main measure that confirms while the slope check fails. The measure needs at least 30 separate days with cases; fewer is inconclusive.
