---
idea: 135-02_laggards-rise-in-broad-rises
brief: 135_laggards-catch-up-when-coins-rise-together
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: most of the run's coins rose together over the last 10 days (breadth clearly above zero), and the coin is far behind the top third of the other coins over those 10 days -> adapted: the breadth condition is kept as a regime: net breadth over 10 days of at least 0.2, meaning at least 60 % of coins up against 40 % down. Inside that regime, "far behind" is made graded: the gap to the leaders, with a graded dead zone.
- Comparison: when the coins did not rise together, the gap says nothing about the coin's next days -> kept: the same gap is measured on out-of-regime bars from the record's prices and other-coin columns.
- Outcome: the coin rises over the next 5 days, more the larger its gap -> kept: 5-bar forward return against the coin's normal drift, graded by the forecast.
- Verdict transfer: yes: both the gap and the breadth come from the coin's own bars and the run's other-coin feed, exactly as the idea defines them, and the horizon is kept.
Forecast: The regime detector reads `CoinsMovingTogetherComponent` (period 10), the mean over 10 days of (coins up − coins down) / coins counted. - When it is at or above 0.2, the bar is "trending". Every other bar is flat, so no position exists outside a broad rise. - Inside the regime, the forecast is `CoinBehindLeadersComponent` (period 10): the mean 10-day log move of the top third of the other coins, minus the coin's own 10-day log move. - It is standardised (window 60, min 20), so an average gap reads about 10. - It is clipped at 0: long only, and a coin ahead of the leaders gets nothing. - It is then passed through `signed_power` with exponent 2 (pivot 10). An ordinary gap is damped toward 0, and a far-behind coin is amplified, smoothly. - The forecast is positive and grows with the square of the gap. It is zero when the coin is not behind or the coins did not rise together.
Config: 135-02_laggards-rise-in-broad-rises_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: The forecast-weighted mean of the coin's 5-bar return minus its normal 5-bar drift, on the non-overlapping 5-bar grid of each window, over grid bars in the regime with forecast > 0. The drift is the coin's mean 5-bar return over all its windows. The t-statistic sums the cases of the same day.
- Supporting check: Recompute the 10-day gap from the record's closes and other-coin closes, then compare two groups on the same 5-bar grid: - in-regime grid bars with a gap above 0; - out-of-regime grid bars (breadth below 0.2, rebuilt from the other-coin columns) with a gap above 0. The check measures the gap-weighted mean excess 5-bar return of the first group minus that of the second (Welch t). It passes if that difference is above 0.
- Confirm: The main measure is above 0 with t ≥ 2 over at least 30 independent days, and the supporting difference is above 0.
- Reject: The main measure is below 0 with t ≤ -2 over at least 30 independent days. Alternatively, the main measure has t < 2 and the supporting difference has Welch t ≤ -2 (laggards do better outside broad rises).
- Inconclusive: Any other result is inconclusive, including a main t between -2 and 2, or a main t ≥ 2 with the supporting difference at or below 0 but above t -2. Fewer than 30 independent days with a positive forecast is also inconclusive.
