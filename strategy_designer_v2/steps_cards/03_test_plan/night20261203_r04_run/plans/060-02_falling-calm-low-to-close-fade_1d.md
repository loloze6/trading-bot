---
idea: 060-02_falling-calm-low-to-close-fade
brief: 060_falling-calm-wide-high-close-fade
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, a day whose close stands far above its low, a push the idea grades by its size -> adapted: the falling, calm market is the header's regime, and "far above" is a regime condition (close-to-low of at least one usual daily move, the convention), graded inside it.
- Comparison: the close-to-low distance against the coin's 30-day daily swing -> kept: the distance as a share of the close, divided by the standard deviation of the last 30 daily returns.
- Outcome: a fall over the next day, larger the further the close stands above the low -> kept: the position is short and grows with the push, over a one-day horizon.
- Verdict transfer: yes: the config builds the same quantity, situation and horizon, so a confirm or a reject of the test is one of the idea.
Forecast: The forecast uses one indicator, the close's height above the day's low in percent of the close, divided by the standard deviation of the last 30 daily returns (`VolatilityScaledDistanceFromHighComponent`: period 1, vol_period 30, source "high", exclude_current 0, base "close", extreme "low"). The position exists only on bars that meet two conditions. The bar is in the falling, calm regime (added by code), and the push is at least 1.0 usual move (a detector rule sends the bar to the `mean_reversion` slot). Every other bar sits in a null slot and the forecast is 0. Inside the situation, the push is standardised against its own past 60 values (mean absolute value about 10) and negated. The forecast is therefore always short, and its size grows linearly with the push in usual moves, up to the cap of -20. It is never positive.
Config: 060-02_falling-calm-low-to-close-fade_1d_config.json
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: Take every bar with forecast below 0 (a case). For each case, compute the coin's next-day return close[t+1]/close[t]-1 minus the coin's mean daily return over all windows. Sign it for the short side. Average it over the cases, with its t computed with the cases of one day summed together.
- Supporting check: On the case bars, regress that signed next-day excess return on abs(forecast). The slope must be positive, so that the gain grows with the size of the push.
- Confirm: The mean signed excess return is above 0 with t ≥ 2, and the supporting slope is positive.
- Reject: The mean signed excess return is below 0 with t ≤ -2, meaning the next day rises more than usual after such pushes.
- Inconclusive: Any t between -2 and 2 is inconclusive, and so is t ≥ 2 with a slope at or below 0. At least 30 distinct case days, all coins together, are needed; with fewer, the result is inconclusive.
