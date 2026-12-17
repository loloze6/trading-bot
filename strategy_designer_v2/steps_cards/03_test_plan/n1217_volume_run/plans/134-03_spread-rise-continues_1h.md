---
idea: 134-03_spread-rise-continues
brief: 134_intraday-volume-concentration-separates-forced-flow
data-instruments: XRP, ADA, ZEC, AAVE, FIL, DOGE, BCH, GRT, CRV, INJ, AVAX, ATOM
data-bar: 1h
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 24-hour rise made on volume spread evenly across the day's hours -> kept: a regime where the 24-bar return is above 0 and the two heaviest hours carry less than half the day's volume (the brief's "most of its volume in one or two bursts").
- Comparison: larger rise and more even volume, then a larger continuation -> adapted: graded inside the regime as the mean of the standardised 24-bar rise and the standardised median/mean evenness of the 24 hourly volumes.
- Outcome: the price keeps rising over the next two days -> kept: long, held 48 hourly bars, judged against the coin's own drift.
- Verdict transfer: yes: the book is long only on evenly-traded 24h rises, sized by rise and evenness, and held for the idea's two days.
Forecast: The regime detector reads two values: the 24-bar percent return, and the share of the last 24 hourly volumes carried by the 2 largest. A bar is in the situation when the return is above 0 and that share is below 0.5. Every other bar is flat. Inside the situation the forecast is the equal-weight mean of two components, each standardised over 60 bars with 20 minimum periods. The first is the 24-bar percent return, clipped at 0. The second is the evenness of the day's volume: the median over the mean of the last 24 hourly volumes, which grows toward 1 and above as volume spreads evenly. The forecast is always positive in the situation and grows with both the rise and the evenness. It is 0 outside the situation, so the book is long only.
Config: 134-03_spread-rise-continues_1h_config.json
Criterion:
- Horizon: 48 bars
- Main measure: The coin's 48-bar forward return minus its mean 48-bar return over all its windows (holding). It is read on the non-overlapping 48-bar grid of each window, on the grid bars where the forecast is above 0. The result is the mean of these excess returns, with t taken with the cases of one day summed, before costs.
- Supporting check: Across the same cases, the slope of the excess return on the forecast is above 0. This means the continuation grows with the rise and the evenness.
- Confirm: The mean excess return is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean excess return is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a slope at or below 0. Fewer than 100 grid cases, over all coins together, is also inconclusive.
