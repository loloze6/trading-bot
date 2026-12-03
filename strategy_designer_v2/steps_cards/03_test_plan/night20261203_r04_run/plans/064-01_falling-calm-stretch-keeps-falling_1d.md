---
idea: 064-01_falling-calm-stretch-keeps-falling
brief: 064_falling-calm-average-stretch-continues
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, calm market, the close stands below its 20-day average, measured in units of its 20-day standard deviation of daily returns. -> kept: the distance below the 20-day SMA in 20-day return-std units; the falling calm regime is added by code.
- Comparison: the further below the average, the larger the fall; coins far below are judged against coins near the average. -> kept: the short position grows with the scaled distance below the average.
- Outcome: a larger fall over the next 5 days. -> kept: 5 bars on daily bars, short side.
- Verdict transfer: yes: the config measures the idea's exact gap and bets on the 5-day fall in proportion to it, only in falling calm markets.
Forecast: The forecast uses one component, MovingAverageDistanceComponent (period 20, sma, base usual_moves, vol_period 20). It is the close's distance from its 20-day SMA, as a fraction of the SMA, divided by the standard deviation of the last 20 daily returns. It is standardised over its past 60 values (min_periods 20), which keeps its sign, then clipped at a maximum of 0. The forecast is 0 at or above the average. Below the average it is negative, a short position that grows continuously with how many usual daily moves the close sits below the average, up to the cap of -20. Outside the falling calm regime the code keeps the book flat.
Config: 064-01_falling-calm-stretch-keeps-falling_1d_config.json
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are bars on each window's non-overlapping 5-bar grid where regime_trend is falling, regime_agitation is calm and forecast < 0. On these cases, the coin's 5-bar forward return minus its normal 5-bar drift (its mean over all windows) is regressed on the forecast. The measure is the slope's t.
- Supporting check: The mean unusual move in the short direction over the same cases: minus the excess 5-bar return, with cases of one day summed together. It must be positive.
- Confirm: The slope is positive with t ≥ 2 (a deeper stretch is followed by a lower excess return), and the supporting check's mean is above 0.
- Reject: The slope has t ≤ -2 (a deeper stretch is followed by a higher return), or the mean unusual move in the short direction has t ≤ -2 (stretched coins rebound).
- Inconclusive: Any other result, including a slope or mean near zero, or one of the right sign with |t| < 2. At least 30 grid cases on at least 20 distinct days are needed; with fewer, the result is inconclusive.
