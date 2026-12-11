---
idea: 122-01_falling-market-weakness-continues
brief: 122_falling-market-weakness-keeps-falling
data-instruments: XRP, ADA, ZEC, INJ, FIL, DOGE, BTC, AVAX, TRX, BCH, LTC, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling market, a coin that has dropped over its past 20 days -> kept: the falling regime is added by code, and the 20-day drop is measured as stated.
- Comparison: the bigger the 20-day drop, the bigger the further fall -> kept: the short position is graded by the size of the drop.
- Outcome: the price keeps falling over the next 10 days -> kept: each bet is held 10 bars, short side only.
- Verdict transfer: yes: the test holds short positions sized by the 20-day drop, inside the falling state only, for 10 days, which is exactly what the idea claims.
Forecast: The forecast is the coin's 20-day percent return (PriceEvolutionComponent, period 20), put on the forecast scale by standardise (window 60, min_periods 20). It is then clipped at a maximum of 0, so it is never long. The forecast is negative (short) when the coin is below its close of 20 days ago, and grows in size the deeper that 20-day drop is. It is 0 when the coin has not dropped over the 20 days. Outside the falling regime it is 0, because the code adds the regime.
Config: 122-01_falling-market-weakness-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use the non-overlapping 10-bar grid of each window, taking only the bars with a forecast below 0. For each such bar, take the coin's return over the next 10 bars minus the coin's mean 10-bar return over all its windows (holding). Regress that excess return on the forecast and read the slope's t. A positive slope means deeper short forecasts are followed by larger falls than holding.
- Supporting check: The forecast-weighted mean excess 10-bar return, in the short direction, on the same cases is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes (a mean above 0).
- Reject: The slope's t is -2 or less, meaning deeper drops are followed by smaller falls or by rebounds relative to holding.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the check failing. Also inconclusive with fewer than 30 independent grid cases with a forecast below 0, all coins and windows together.
