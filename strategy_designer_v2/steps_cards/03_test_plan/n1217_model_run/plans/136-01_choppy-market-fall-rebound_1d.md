---
idea: 136-01_choppy-market-fall-rebound
brief: 136_choppy-market-scaled-fall-rebound
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy market, a coin's one-day fall in units of its 20-day swing of daily returns -> adapted: the choppy regime is added by step 3's code, and inside it the fall is graded (deeper fall, larger position; zero on up days).
- Comparison: the fall against the 20-day standard deviation of daily returns -> kept
- Outcome: a larger rise over the next two days, growing with the fall -> kept: a long held 2 daily bars, judged on whether the gain grows with the fall's size.
- Verdict transfer: yes: the forecast is the scaled fall itself, held long for two days only in choppy regime bars, so a growing excess rise confirms the idea and a shrinking one rejects it.
Forecast: One component, LargestScaledRiseInWindowComponent with period 1, vol_period 20, side "down" and base "std". On each bar it gives max(0, -(close[t]/close[t-1] - 1)) / s20, where s20 is the standard deviation of the last 20 daily returns, today's included. Standardise (window 60, min_periods 20) scales it to about 10 for an average past reading, capped at 20. The forecast is 0 on up and flat days. It is positive on down days and grows linearly with the fall in 20-day swings. It is never negative. Step 3's code keeps the book flat outside the choppy regime.
Config: 136-01_choppy-market-fall-rebound_1d_config.json
Regime: choppy (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The bars are choppy-regime bars on a non-overlapping 2-bar grid in each window. On those bars, the coin's 2-day forward return close[t+2]/close[t] - 1, minus the coin's mean 2-day return over all its windows (holding), is regressed on the forecast. The measure is the slope's t, with the cases of one day pooled.
- Supporting check: On the grid bars with forecast > 0, the mean of the same excess 2-day return is above 0.
- Confirm: The idea is confirmed only if both hold: the slope's t is 2 or more, and the supporting check's mean excess return is positive.
- Reject: The idea is rejected if the slope's t is -2 or less.
- Inconclusive: A slope t strictly between -2 and 2 is inconclusive, and so is a slope t of 2 or more with a mean excess return that is not positive. The test needs at least 100 choppy grid bars in total, including at least 40 days with forecast > 0; with fewer it is inconclusive.
