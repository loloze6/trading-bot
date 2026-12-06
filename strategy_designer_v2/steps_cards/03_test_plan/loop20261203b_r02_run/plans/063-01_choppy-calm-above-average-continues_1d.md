---
idea: 063-01_choppy-calm-above-average-continues
brief: 063_choppy-calm-average-stretch-continues
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the close stands above its 20-day average, measured in units of its 20-day standard deviation of daily returns -> kept: the regime line handles choppy calm, `MovingAverageDistanceComponent` (sma 20, usual_moves, vol 20) gives the distance, and a clip at 0 keeps only the above side.
- Comparison: the farther above, the larger the rise -> kept: the forecast grows linearly with the swing-scaled distance.
- Outcome: a larger rise over the next 10 days -> kept: each bet is held for 10 daily bars and judged on the 10-day return.
- Verdict transfer: yes: the test measures this exact distance, inside the named regime, over the named horizon, on the idea's long side.
Forecast: The forecast is the close's distance from its 20-day simple average, divided by the standard deviation of the last 20 daily returns. It is standardised against its own past 60 values and then clipped at 0. It is positive and grows linearly with that distance when the close is above the average. It is 0 at or below the average. The regime line keeps it at 0 outside choppy calm markets.
Config: 063-01_choppy-calm-above-average-continues_1d_config.json
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Cases are bars on each window's non-overlapping 10-bar grid that are in the regime with forecast > 0. For each case, take forecast/10 times the coin's excess return over the next 10 bars. The excess return is close[t+10]/close[t]-1 minus the coin's mean 10-bar return over all its windows. The measure is the mean of these values and its t, with cases on the same day summed into one.
- Supporting check: On the same cases, the least-squares slope of the excess 10-bar return on the forecast is above 0.
- Confirm: The main mean is above 0 with t ≥ 2, and the slope is above 0.
- Reject: The main mean is below 0 with t ≤ -2.
- Inconclusive: These results neither confirm nor reject: - t between -2 and 2; - t ≥ 2 with a slope at or below 0; - fewer than 100 cases.
