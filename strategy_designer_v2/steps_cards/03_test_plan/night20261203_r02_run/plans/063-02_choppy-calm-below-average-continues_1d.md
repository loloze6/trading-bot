---
idea: 063-02_choppy-calm-below-average-continues
brief: 063_choppy-calm-average-stretch-continues
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the close stands below its 20-day average -> kept: the brief's regime plus a forecast that is zero at or above the average.
- Comparison: the distance below the average, in units of the coin's 20-day standard deviation of daily returns -> kept: MovingAverageDistance with base "usual_moves" computes exactly this.
- Outcome: the farther below, the larger the fall over the next 10 days -> kept: a short graded by the distance, held for 10 bars.
- Verdict transfer: yes: the test measures the idea's own distance, side and horizon, so a confirm or a reject carries over to the idea.
Forecast: The forecast is built inside the brief's choppy calm regime, which code adds. It uses one indicator: (close − SMA20) / SMA20 / s20, where s20 is the standard deviation of the last 20 daily returns. That is the close's distance from its 20-day average in usual daily moves. The value is standardised against its own past 60 values (target 10, cap 20) and then clipped at a maximum of 0. The forecast is therefore 0 when the close is at or above its average, and it is never positive. Below the average it is negative (a short), starting from 0 at the average and growing continuously with the swing-scaled distance, up to −20.
Config: 063-02_choppy-calm-below-average-continues_1d_config.json
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use the bars in the regime with forecast < 0, sampled on a non-overlapping 10-bar grid per window. On these bars, take the OLS slope of the coin's 10-bar excess return on the forecast. The excess return is close[t+10]/close[t] − 1 minus the coin's mean 10-bar return over all windows (holding the coin). A positive slope means a deeper short is followed by a larger fall.
- Supporting check: On the same cases, the deepest third of forecasts (most negative) has a mean 10-bar excess return below 0.
- Confirm: The slope's t is 2 or more and the supporting check passes (mean excess return of the deepest third below 0).
- Reject: The slope's t is −2 or less (a deeper stretch is followed by a move back up toward the average).
- Inconclusive: A slope t between −2 and 2, or a t of 2 or more while the deepest-third mean excess return is not below 0. The test also needs at least 50 independent cases (grid bars in the regime with forecast < 0), otherwise it is inconclusive.
