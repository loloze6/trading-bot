---
line: 7.g patterns
backtest: 054-02.b1.b1_reclaim-rebound-after-deep-fall_1d
idea tested: 054-02.b1.b1_reclaim-rebound-after-deep-fall
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4729 USD
---
## Findings
- **F1:** In falling agitated markets, the coin's next 5-day unusual move rises with its 60-day return rather than with the depth of its fall: Spearman rho +0.33 (p 0.0095, 62 independent 5-day cases, offset-0 grid), OLS slope +0.157 (t 2.53). The deepest-fall tercile (mean 60-day return −52 %) has an unusual move of −0.9 % (t −0.26, hit 48 %). The shallowest tercile (−13 %) has +5.2 % (t 2.10, 15 days, hit 71 %).
- **F2:** The reversed grading holds across all five 5-day grid offsets, with rho from +0.21 to +0.40 (p 0.002 to 0.11; the shallow half is above 0 with t 1.86 to 2.61 in every offset). It also holds at 3 days (rho +0.27, p 0.005, 106 cases), at 10 days (rho +0.34, p 0.06, 30 cases), and with the 60-day return scaled by its volatility (5 days: rho +0.26, p 0.04).
- **F3:** The pattern belongs to the falling agitated regime: on every other regime's 5-day cases it is faint (rho +0.08, p 0.04, 693 cases), against +0.33 inside the regime.
- **F4:** The pattern is not uniform. Per coin, rho is +0.55 for BTC (18 cases), +0.54 for LTC (16) and +0.43 for ZEC (12), but −0.18 for XRP (16). Per year, it comes from 2021 (rho +0.44, 32 cases), with 2020 near zero (+0.01, 23 cases).
- **F5:** The tested idea's own cases already point the same way. The slope of the unusual move on the forecast (which grows with the depth of the fall) is −0.0055, so the book sized up where the move was smallest. In a position on 3.8 % of the regime's coin-days, its mean bar return in the regime was +0.032 %, against +0.52 % for holding the coin there.
- **F6:** The brief's monthly-low reclaim is rare on the grid: 2 of 103 falling agitated 5-day cases. No other angle stood out in the regime. Quintiles of the 1-day return, 5-day return, 20-day return, range against its 20-day mean, close location, relative volume, distance to the 30-day low and down-day streak all had |rho| ≤ 0.11 with p ≥ 0.29. The weekday and year splits (7 and 4 groups, 5 to 21 cases each) are within what chance gives over that many looks.

## Ideas
- `054-02.b1.b1.g1_reclaim-rebound-after-shallow-fall` (from F1, F2, F5): In a falling, agitated market, when a coin's day trades below its lowest price of the past 30 days but closes back above that low, it rises over the next 5 days, and the rise is larger the smaller the coin's fall over the past 60 days.
- `054-02.b1.b1.g2_falling-agitated-shallow-decline-strength` (from F1, F2, F3, F4): In a falling, agitated market, a coin rises over the next 5 days, and the rise is larger the higher its 60-day return (the smaller its fall over the past 60 days).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
