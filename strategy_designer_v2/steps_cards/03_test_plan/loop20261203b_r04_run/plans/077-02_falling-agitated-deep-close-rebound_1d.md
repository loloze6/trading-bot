---
idea: 077-02_falling-agitated-deep-close-rebound
brief: 077_falling-calm-peak-depth-continues
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, the close sits below its highest high of the past 20 days, measured in the 20-day standard deviation of daily returns -> kept: the regime line is added by code, and the depth comes from `VolatilityScaledDistanceFromHighComponent` (20-bar high, 20-bar return std).
- Comparison: the further below the high, the larger the rise -> kept: the position grows linearly with the depth.
- Outcome: the coin rises over the next three days -> kept: 3 bars on daily bars, long side.
- Verdict transfer: yes: the depth, the regime and the 3-day rise are measured as the idea states them, so a confirm or a reject of the graded long applies to the idea.
Forecast: One component computes (close − highest high of the last 20 bars, today included) / that high / the std of the last 20 daily returns. This is a non-positive depth in usual daily moves. It is standardised against its own past 60 values (about −10 at the usual depth, capped at −20) and then negated. The forecast is therefore long, 0 when the close is at the 20-day high, and grows linearly with how many usual moves the close sits below that high. It is never negative. Outside the falling, agitated regime the code's regime keeps the forecast at 0.
Config: 077-02_falling-agitated-deep-close-rebound_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: On the non-overlapping 3-bar grid of each window, take the in-regime bars with a forecast above 0. For each, compute the coin's 3-day return from that bar's close, minus the coin's mean 3-day return over all its windows. Regress this excess return on the bar's forecast; the result is the slope and its t.
- Supporting check: The forecast-weighted mean of those excess 3-day returns is above 0.
- Confirm: The slope is positive with t ≥ 2, and the forecast-weighted mean excess return is above 0.
- Reject: The slope is negative with t ≤ −2.
- Inconclusive: Any slope with −2 < t < 2 is inconclusive. A positive slope with t ≥ 2 whose weighted mean excess return is ≤ 0 is also inconclusive. Fewer than 50 grid cases in the regime is inconclusive whatever the t.
