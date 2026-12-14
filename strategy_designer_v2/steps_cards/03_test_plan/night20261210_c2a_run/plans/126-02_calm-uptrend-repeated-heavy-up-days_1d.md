---
idea: 126-02_calm-uptrend-repeated-heavy-up-days
brief: 126_rising-calm-volume-burst-continues
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: up days on volume above the coin's 30-day average, counted over the last 5 days -> adapted: the count is made graded as the summed up-day volume of the last 5 days in 30-day mean volumes, counted only above its usual level.
- Comparison: each day's volume against the coin's own 30-day average -> kept
- Outcome: a larger rise over the next 5 days, upward -> kept
- Verdict transfer: yes: the forecast is the idea's graded count, held 5 days in the rising calm regime, and judged on the 5-day rise.
Forecast: The forecast is built from `UpDayVolumeShareComponent` with period 5, base "mean_volume" and base_period 30. It sums the volume of the last 5 days that closed up, counted in 30-day mean daily volumes, so it grows with the number of up days and with how heavy they traded. This is standardised against its own past 60 values, where about 10 is its usual level, and clipped from below at 10. It is then averaged at equal weight with a constant of -10, so the forecast is (max(x, 10) - 10) / 2. The forecast is 0 when up-day volume is at or below its usual level, and it rises smoothly up to +5 as more and heavier up days pile up. It is never negative (long only). The regime line keeps the book flat outside rising calm.
Config: 126-02_calm-uptrend-repeated-heavy-up-days_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the in-regime bars on each window's non-overlapping 5-bar grid. For each bar, take the coin's 5-bar forward return minus the coin's mean 5-bar return over all windows. Regress that excess return on the bar's forecast and read the t of the slope.
- Supporting check: On the same grid, compare two groups of in-regime bars: those with forecast > 0 and those with forecast 0. The mean excess 5-bar return of the first group minus that of the second must be above 0.
- Confirm: The slope's t is 2 or more and the supporting difference is positive.
- Reject: The slope's t is -2 or less, meaning heavier up-day volume is followed by a weaker 5-day return.
- Inconclusive: A slope t between -2 and 2 is inconclusive. A t of 2 or more with a non-positive supporting difference is also inconclusive. So is any result with fewer than 30 grid cases where the forecast is > 0, or fewer than 100 in-regime grid cases in total.
