---
idea: 133-01_laggard-catches-broad-rise
brief: 133_laggards-catch-broad-market-moves
data-instruments: BCH, ALGO, XMR, AAVE, FIL, DOGE, LDO, ZEC, GRT, LTC, TRX, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: b218bb163bde
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: most of the run's coins rose together over 3 days, and this coin rose less than their average -> kept: the regime holds only while the share of coins rising, averaged over the last 3 days, is above zero, the market's 3-day move is up, and the coin's 3-day move is below the market's.
- Comparison: the coin's 3-day rise against the run's coins' average 3-day rise -> kept: the coin's 3-day log move minus the market's, with the gap graded by its size.
- Outcome: the coin itself rises over the next 5 days, more with a wider gap, broader breadth and a larger market rise against its usual 3-day swing -> kept: long only, graded by the three, held 5 bars and judged on the coin's own return net of its drift.
- Verdict transfer: yes: the book is long only in the idea's situation, graded by the idea's three strengths, and judged on the coin's own 5-day rise.
Forecast: The forecast is zero outside the situation. The regime detector reads three measures on the last 3 daily bars: - breadth: `CoinsMovingTogetherComponent`, period 3; - the market's move: `MarketMoveComponent`, period 3; - the coin's move against the market: `CoinAgainstMarketComponent`, period 3. A bar is in the situation only when breadth is above 0, the market's move is above 0 and the coin's move against the market is below 0. Inside the situation the forecast is the equal-weighted mean of three graded parts, each standardised over its past 60 values: - the gap behind the market, negated, so a wider lag gives a larger value; - the breadth, so more coins rising gives a larger value; - the market's 3-day move. Standardise divides it by its usual absolute 3-day size, which is the rise measured against the market's usual swing. All three parts are positive inside the situation, so the forecast is long, near 10 for a typical case and up to 20 for an extreme one. A final clip at 0 keeps it long only.
Config: 133-01_laggard-catches-broad-rise_1d_config.json
Criterion:
- Horizon: 5 bars
- Main measure: Use each window's non-overlapping 5-bar grid. A case is a grid bar with forecast above 0. For each case, take the coin's return over the next 5 bars minus the coin's mean 5-bar return over all its windows (holding the coin). The measure is the mean of this excess, with its t; cases on the same day are summed into one piece of evidence.
- Supporting check: The mean excess over cases with forecast above the cases' median is at least the mean excess over the remaining cases.
- Confirm: The mean excess is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean excess is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a t ≥ 2 with a failed supporting check. With fewer than 30 distinct case days, the result is inconclusive whatever the t.
