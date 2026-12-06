---
idea: 100-03_post-rebound-weeks-slide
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
- Situation: in a rising calm market, a one-day fall measured against the coin's 30-day usual daily move -> adapted: the fall in 30-day return standard deviations, graded (larger fall, larger short) and softened by a graded dead zone, inside the rising calm regime added by code.
- Comparison: the fall's size against the coin's 30-day usual daily move -> kept
- Outcome: the coin declines from the third to the twentieth day after the fall, more after larger falls -> kept: a short opened at day 2's close, after the rebound days, and held 18 bars.
- Verdict transfer: yes: the short is sized by the lagged fall and held exactly over days 3 to 20, so its excess return confirms or rejects the claimed slide and its growth with fall size.
Forecast: The forecast reads the one-day return of the bar two days earlier, divided by the standard deviation of the 30 daily returns ending that day (`VolatilityScaledReturnComponent`, period 1, vol_period 30, lag 2). It is standardised over its past 60 values. It is then clipped at 0 from above, so only falls count. It is then squared with its sign kept (`signed_power`, exponent 2, pivot 10), so small falls give almost nothing and large falls give much more. The forecast is negative (short) on the bar two days after a fall, and its size grows with that fall in usual moves. It is zero after an up day and outside rising calm, and it is never positive. Each short bet is held 18 bars, from day 2's close to day 20's close, so it skips the brief rebound.
Config: 100-03_post-rebound-weeks-slide_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 18 bars
- Main measure: The cases are short bets: a drop of the forecast of at least 2 points, read once per 18-bar grid cell. For each case, take the coin's return from that bar's close over 18 bars, minus the coin's normal 18-bar drift (holding the coin, all windows), in the short direction. The measure is the mean of this excess return over the cases, with its t clustered by day, before costs.
- Supporting check: Split the cases at the median of |forecast| at entry. The mean excess short return of the larger half, minus that of the smaller half, must be above 0.
- Confirm: The mean excess short return has t >= 2 and the supporting check passes (larger-half minus smaller-half > 0).
- Reject: The mean excess short return has t <= -2, meaning the coin rises more than its drift after falls.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is t >= 2 when the larger falls do not earn more than the smaller ones. So is any result with fewer than 30 cases or fewer than 30 distinct case days.
