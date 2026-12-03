---
idea: 102-01_closeness-to-mean-in-swings
brief: 102_rising-agitated-average-pullback-bounce
data-instruments: XRP, TRX, XMR, INJ, GRT, DOGE, CRV, ADA, AAVE, FIL, ATOM, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 2566d61df44e
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, a coin's close sits some gap above its 200-day mean, counted in its usual 30-day daily swing -> kept: the regime is added by code; the gap is `MovingAverageDistanceComponent` (SMA 200, usual_moves, vol_period 30).
- Comparison: smaller gaps against larger gaps -> kept: the "proximity" form grows as the gap shrinks, so the position grows with closeness.
- Outcome: a larger rise over the next 5 days -> kept: 5-day forward return, holding 5 bars.
- Verdict transfer: yes: the test measures this closeness, inside this regime, against this 5-day rise.
Forecast: The forecast uses one indicator, the close's distance above its 200-day simple mean. The distance is a fraction of the mean, divided by the standard deviation of the last 30 daily returns. It is turned into a proximity, 1 / (1 + max(0, distance)): this is 1 at the mean and shrinks toward 0 as the close stands more usual swings above it. The proximity is standardised against its own past 200 values, so an average reading gives about +10. It is always positive, so the forecast is long only. The position is larger the nearer the pullback brings the close to the 200-day mean, in the coin's own swings. Outside rising agitated bars, the code's regime keeps the forecast at 0.
Config: 102-01_closeness-to-mean-in-swings_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On each window's non-overlapping 5-bar grid, take the bars with forecast > 0 (the rising agitated bars). Regress the coin's 5-bar forward return, minus the coin's mean 5-bar return over all windows (holding), on the forecast. Report the slope's t, with the cases' deviations summed per day.
- Supporting check: On the same cases, the mean excess 5-bar return of the top third of forecasts minus that of the bottom third must be above 0.
- Confirm: The slope's t is 2 or more and the top-minus-bottom-third difference is positive.
- Reject: The slope's t is -2 or less: closer pullbacks rise less, or keep falling more.
- Inconclusive: A slope t between -2 and 2 is inconclusive. A t of 2 or more with a top-minus-bottom difference of 0 or below is also inconclusive. The test needs at least 30 independent 5-bar cases (days) in the regime across all coins and windows; with fewer, the result is inconclusive.
