---
idea: 135-01_rising-market-shock-next-rise
brief: 135_rising-market-two-sided-shock-lift
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising market, the last day's absolute move against its usual 20-day swing -> kept: the header's `rising` regime, and |r|/s built as the day's rise in usual moves plus the day's fall in usual moves (20-day std).
- Comparison: larger shocks against ordinary days, of either sign -> kept: the position grows with the shock in usual moves, and is judged against holding the coin.
- Outcome: the coin rises over the next day -> kept: horizon 1 daily bar, long.
- Verdict transfer: yes: the forecast is the idea's shock size inside the idea's regime, and the next-day gain per unit of it is what the idea claims.
Forecast: The forecast is the sum of two `LargestScaledRiseInWindowComponent` readings, each over 1 bar with a 20-day volatility base. The first, with side "up", is the day's rise in usual one-bar moves, 0 on down days. The second, with side "down", is the day's fall in usual one-bar moves, 0 on up days. Each is standardised over 60 bars with equal weights. On any day only one of them is non-zero, so the forecast is |r|/s on the forecast scale. It is long, and grows continuously with the size of the day's move against its 20-day swing, whatever that move's sign. It is near zero after a quiet day and never negative. The code adds the rising regime: the book is flat on every bar outside it.
Config: 135-01_rising-market-shock-next-rise_1d_config.json
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: On rising-regime bars, regress the coin's next-day return, minus its mean daily return over all windows, on the bar's forecast. The result is the slope with its t, using every bar (h = 1, so the samples do not overlap), pooled over coins and windows.
- Supporting check: On rising-regime bars in the top fifth of the forecast, the mean next-day excess return over holding is above 0 on up-shock days and on down-shock days, each taken separately.
- Confirm: The slope is positive with t ≥ 2, and the supporting check passes for both signs.
- Reject: The slope is negative with t ≤ -2.
- Inconclusive: Any slope with t between -2 and 2 is inconclusive. A slope with t ≥ 2 whose supporting check fails for one sign is also inconclusive. The test needs at least 300 rising-regime bars with a forecast, and at least 30 top-fifth bars of each sign.
