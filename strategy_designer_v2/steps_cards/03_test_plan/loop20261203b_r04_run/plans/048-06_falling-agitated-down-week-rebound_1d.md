---
idea: 048-06_falling-agitated-down-week-rebound
brief: 048_scaled-week-moves-continue-both-ways
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a week in which the coin fell -> kept: the regime is added by code, and the forecast is zero unless the 7-day return is negative.
- Comparison: the 7-day fall in units of its 30-day standard deviation of daily returns -> kept: the 7-day return divided by the 30-day daily-return std. The constant sqrt(7) factor cancels under `standardise`.
- Outcome: it rises over the next 3 days, more so the larger the scaled fall -> adapted: "more so" is made graded, so the long position grows with the scaled fall and is held 3 bars.
- Verdict transfer: yes: the config measures the idea's own scaled fall, inside its own regime, and holds for its own 3-day horizon.
Forecast: The forecast is `VolatilityScaledReturnComponent` with `period` 7 and `vol_period` 30. That is the 7-day return divided by the 30-day std of daily returns (times sqrt(7)). It is standardised over its past 60 values, then negated, then clipped at 0. The forecast is 0 whenever the week did not fall. After a down week it is positive, and it grows in proportion to the fall measured in the coin's own daily swings, up to the cap of 20. It is never negative (long only). The code adds the falling-agitated regime, so the forecast is 0 outside it.
Config: 048-06_falling-agitated-down-week-rebound_1d_config.json
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the bars of each window's non-overlapping 3-bar grid with forecast > 0. On each, take the coin's 3-bar forward return close[t+3]/close[t]-1 minus the coin's mean 3-bar return over all its windows. Measure the forecast-weighted mean of these excess returns and its t, with cases on the same day summed into one deviation.
- Supporting check: The mean excess 3-bar return of cases in the top half of forecast exceeds that of the bottom half (difference above 0).
- Confirm: The forecast-weighted mean excess return is above 0 with t >= 2, and the top-half minus bottom-half difference is above 0.
- Reject: The forecast-weighted mean excess return is below 0 with t <= -2.
- Inconclusive: A t between -2 and 2, or t >= 2 with the supporting check failing. Fewer than 30 cases, or fewer than 20 distinct days, is inconclusive whatever the t.
