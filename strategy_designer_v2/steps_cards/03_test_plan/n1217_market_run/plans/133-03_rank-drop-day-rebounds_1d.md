---
idea: 133-03_rank-drop-day-rebounds
brief: 133_market-gap-reverses
data-instruments: BCH, ATOM, ZEC, CRV, FIL, DOGE, AVAX, LTC, DOT, TRX, LDO, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: b68eca8c56ec
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's place among the market's 25 large coins drops in one day -> kept: the coin's place among the market's other coins over the bar (`coin_rank`, period 1) is below the middle, used as the regime.
- Comparison: the more places lost that day, the larger the rise -> adapted: the forecast is graded by how far below the middle the bar's place sits.
- Outcome: the coin rises over the next three days -> kept: long, held 3 daily bars.
- Verdict transfer: yes: the test measures the rise after a one-day drop in place, and its growth with the drop, over the idea's own three days.
Forecast: One indicator, `CoinRankAmongCoinsComponent` with period 1. Its value is the coin's share of the market's other coins that moved less than it on the bar, minus 0.5, so it runs from -0.5 (the weakest coin that day) to +0.5. The regime detector reads the same indicator and holds a position only on bars where it is below 0, meaning the coin's place among the coins dropped that day. Everywhere else the forecast is 0. Inside the regime the value is standardised against its past 60 values, negated, and clipped at 0. The forecast is therefore long, and it grows from near 0 for a coin just below the middle to the cap of 20 for the weakest coin of the day. It is never short.
Config: 133-03_rank-drop-day-rebounds_1d_config.json
Criterion:
- Horizon: 3 bars
- Main measure: The coin's 3-bar return from each signal bar's close, minus the coin's mean 3-bar return over all its windows (holding), averaged over the cases. A case is a bar with a forecast above 0, on a non-overlapping 3-bar grid in each window. The t of the mean counts the cases of one day together.
- Supporting check: Over the same cases, regress the excess return on the forecast. The slope must be positive, with t ≥ 1.
- Confirm: The mean excess 3-bar return is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean excess 3-bar return is below 0 with t ≤ -2.
- Inconclusive: A t between -2 and 2 is inconclusive. So is a confirming main measure whose slope check fails. At least 100 grid cases spread over at least 60 distinct days are required, else the result is inconclusive.
