---
idea: 122-01_young-deep-fall-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a leg down that is deep in usual daily swings (30-day std) and young since its closing high -> kept: the regime is the code's falling-agitated condition, and inside it the depth below the 90-day closing high in 30-day stds is divided by the days since that high.
- Comparison: deeper and younger legs against shallower and older ones, and against holding the coin -> kept: the forecast grows with depth and shrinks with age, and the criterion compares returns against the coin's drift and between large and small forecasts.
- Outcome: the coin rises over the next 5 days -> kept: a long position held for 5 bars.
- Verdict transfer: yes: the forecast is the idea's own depth-per-day-of-leg reading inside its regime, held for its 5-day horizon.
Forecast: The forecast uses `LegFallSpeedInUsualMovesComponent` with period 90 and vol_period 30. - Its raw value is the close's fall below its highest close of the last 90 days, counted in 30-day standard deviations of daily returns, divided by the days since that high. - It is standardised against its own past 90 values, so it averages about 10 when a fall is present. - It is never negative, so the book is long only. - It is 0 at a fresh closing high. It grows the deeper the fall goes in usual swings and the younger the leg is. It shrinks as the leg ages. - The regime line keeps it at 0 outside falling-agitated bars.
Config: 122-01_young-deep-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: - The sample is the non-overlapping 5-bar grid of each window, on bars with forecast > 0. - For each case, take the coin's 5-bar return minus that coin's mean 5-bar return over all windows. - Average these excess returns weighted by the forecast. - The t treats the cases of one day as one piece of evidence (their deviations summed per day).
- Supporting check: On the same cases, the mean excess return of the upper half of forecasts minus that of the lower half (young sharp legs minus old or shallow ones) is above 0.
- Confirm: The forecast-weighted mean excess 5-bar return is positive with t >= 2, and the upper-minus-lower difference is above 0.
- Reject: The forecast-weighted mean excess 5-bar return is negative with t <= -2.
- Inconclusive: - Any t between -2 and 2 is inconclusive. - A main t >= 2 whose upper-minus-lower difference is 0 or below is also inconclusive. - At least 30 distinct case days are needed; fewer is inconclusive.
